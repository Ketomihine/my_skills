# Spatialdata - Tutorials

**Pages:** 46

---

## Tutorials — spatialdata

**URL:** https://spatialdata.scverse.org/en/stable/tutorials/notebooks/notebooks.html

**Contents:**
- Tutorials
- Contents
- Tutorials#
- Basic#
- Intermediate#
- Technology-specific#
- Advanced#
- External tutorials#

Notebooks tailored to showcase specific functionalities of the SpatialData ecosystem. See the bottom of this page for links to analysis tutorials for external methods that use SpatialData as a data model.

Many different technologies can be visualised out-of-the-box. See below for a couple of examples. See the example datasets for additional technologies represented in SpatialData.

Advanced tutorials that showcase more complex functionalities of the SpatialData ecosystem.

Links to the tutorials for (some) external analysis methods that use SpatialData as a data model.

Squidpy: Spatial Single Cell Analysis in Python

SPArrOW: A library for Spatial Transcriptomics Data Analysis

SOPA: Spatial-omics pipeline and analysis

Bento: a toolkit for subcellular analysis of spatial transcriptomics data

A hands-on introduction into the analysis of targeted spatial transcriptomics data using the SPArrOW pipeline developed by the Yvan Saeys group (VIB)

Data formats (advanced)

---

## 

**URL:** https://spatialdata.scverse.org/en/stable/_sources/tutorials/notebooks/datasets/README.md

---

## Technology focus: SpaceM — spatialdata

**URL:** https://spatialdata.scverse.org/en/stable/tutorials/notebooks/notebooks/examples/technology_spacem.html

**Contents:**
- Technology focus: SpaceM
- Contents
- Technology focus: SpaceM#
- Loading the data#
- Visualise the data#
  - Ablation marks#
  - Cells#
  - Ions as measured with MALDI imaging mass spectrometry#
  - Ions deconvolved to cells#
- Analysis#

SpaceM (spatial single-cell metabolomics) is a method for detecting metabolites on single cells, combined with a fluorescence-based readout and morpho-spatial features. It uses MALDI imaging mass spectrometry and microscopy before (pre-MALDI) and after (post-MALDI).

Rappez, L., Stadler, M., Triana, S. et al. SpaceM reveals metabolic states of single cells. Nat Methods 18, 799–805 (2021).

This notebook illustrates how to visualize a SpaceM dataset, and how to extract and further analyze ion spectra (in a much simplified way).

Please download the data from here: SpaceM dataset (small) and rename it (eventually using symlinks) to spacem_helanih3t3.zarr.

The dataset above is a subset of the original data that is used to reduce runtime. If you want to rerun the analysis using the full dataset please download the data from here instead SpaceM dataset.

For high-throughput experiments, typically 40-well slides are used. Each well can (theoretically) contain more then one measured MALDI ion image. Therefore, all items are named with IDs. Here, we select one for visualization.

All SpatialData elements are named with unique (configurable) names.

The layout is a shapes layer with all wells of a slide as polygons. Similarly, the MALDI regions contain polygons for measure ion images.

Get the well’s bounding box as region of interest for plotting.

During SpaceM data processing, ablation marks are segmented matched to ion images from METASPACE. For this, it is important that the segmented ablation marks are labeled in the same order as the corresponding pixels in the ion image. Ion images are three-dimensional and provide ion counts (or intensities) for dimensions (Y × X × detected ions).

The AnnData table’s X matrix is a “flattened” ion image of dimensions (pixels × ions).

Names of detected ions are stored in var_names. Since this dataset is integrated from many METASPACE datasets, if ions are detected only in some of them but not in others, the X matrix may contain NaN. Ion formulas are ambiguous and can represent different metabolites, which need to be confirmed by detailed inspection on METASPACE or further targeted measurments. Names of possible candidates are stored in a moleculeNames column in the var dataframe.

Which metabolites are biologically meaningful depends on the biological question and pathways involved. Just for the purpose of visualization, ions with a good colocalization to cells are interesting. Such ions are typically fluorescein “C20H12O5-H” or any long lipids like “C18H34O2-H”, C18.*, C19.*, if detected.

Raw ion intensities from ion images are deconvolved and mapped to segmented cells by some advanced algorithms. They are stored in the AnnData table’s X matrix for cell labels.

Since we use a single table, it contains annotations of other SpatialData elements. Select the AnnData for cells and ion detected for these cells (not NaN).

UMAP before data integration

With differential analysis, we can identify what metabolites make up the difference between clusters of cells.

We use a series of 1-vs-rest Wilcoxon rank-sum tests for each ion:

1583 rows × 124 columns

Visualize the highest-ranking ion for each group:

Technology focus: Xenium

Implicit performance improvements when plotting raster data

**Examples:**

Example 1 (unknown):
```unknown
import json

import numpy as np
import pandas as pd
import scanpy as sc
import spatialdata as sd
import spatialdata_plot  # noqa: F401

COORD_SYS_GLOBAL = "global"
INSTANCE_KEY = "instance_id"
YX = ("y", "x")
```

Example 2 (unknown):
```unknown
spatialdata_path = "./spacem_helanih3t3.zarr"
```

Example 3 (unknown):
```unknown
spacem_sdata = sd.read_zarr(spatialdata_path)
adata = spacem_sdata.tables["table"]
spacem_sdata
```

Example 4 (unknown):
```unknown
SpatialData object, with associated Zarr store: /Users/macbook/embl/projects/basel/spatialdata-sandbox/spacem_helanih3t3/data.zarr
├── Images
│     ├── 'Slide2.B2.post_maldi': DataTree[cyx] (2, 2675, 2675), (2, 1337, 1337), (2, 668, 668)
│     ├── 'Slide2.B2.pre_maldi': DataTree[cyx] (2, 2675, 2675), (2, 1337, 1337), (2, 668, 668)
│     ├── 'Slide2.H3.post_maldi': DataTree[cyx] (2, 2675, 2675), (2, 1337, 1337), (2, 668, 668)
│     └── 'Slide2.H3.pre_maldi': DataTree[cyx] (2, 2675, 2675), (2, 1337, 1337), (2, 668, 668)
├── Labels
│     ├── 'Slide2.B2.0.ablation_marks': DataTree[yx] (2675, 2675), (1337, 1337), (668, 668)
│     ├── 'Slide2.B2.0.cells': DataTree[yx] (1662, 1724), (831, 862), (415, 431)
│     ├── 'Slide2.H3.0.ablation_marks': DataTree[yx] (2675, 2675), (1337, 1337), (668, 668)
│     └── 'Slide2.H3.0.cells': DataTree[yx] (1659, 1720), (829, 860), (414, 430)
├── Points
│     └── 'Slide2.maldi_points': DataFrame with shape: (<Delayed>, 8) (2D points)
├── Shapes
│     ├── 'Slide2.layout': GeoDataFrame shape: (40, 1) (2D shapes)
│     └── 'Slide2.maldi_regions': GeoDataFrame shape: (2, 1) (2D shapes)
└── Tables
      └── 'table': AnnData (14425, 327)
with coordinate systems:
    ▸ 'Slide2.B2.0', with elements:
        Slide2.B2.post_maldi (Images), Slide2.B2.pre_maldi (Images), Slide2.B2.0.ablation_marks (Labels), Slide2.B2.0.cells (Labels)
    ▸ 'Slide2.H3.0', with elements:
        Slide2.H3.post_maldi (Images), Slide2.H3.pre_maldi (Images), Slide2.H3.0.ablation_marks (Labels), Slide2.H3.0.cells (Labels)
    ▸ 'global', with elements:
        Slide2.B2.post_maldi (Images), Slide2.B2.pre_maldi (Images), Slide2.H3.post_maldi (Images), Slide2.H3.pre_maldi (Images), Slide2.B2.0.ablation_marks (Labels), Slide2.B2.0.cells (Labels), Slide2.H3.0.ablation_marks (Labels), Slide2.H3.0.cells (Labels), Slide2.maldi_points (Points), Slide2.layout (Shapes), Slide2.maldi_regions (Shapes)
```

---

## Implicit performance improvements when plotting raster data — spatialdata

**URL:** https://spatialdata.scverse.org/en/stable/tutorials/notebooks/notebooks/examples/speed_up_illustration.html

**Contents:**
- Implicit performance improvements when plotting raster data
- Contents
- Implicit performance improvements when plotting raster data#
- 1 Single-Scale Images#
  - 1.1 Default Behavior#
  - 1.2 Options#
- 2 Multi-Scale Images#
  - 2.1 Default Behavior#
  - 2.2 Options#
- 3 Datashader Support for Shapes and Points#

This notebook illustrates how performant rendering (enabled by default) is achieved in spatialdata-plot when rendering images/labels and what to consider when plotting multiscale-images/-labels. A heuristic approach is used to achieve fast rendering times, however, there are multiple ways to change the default behavior.

Furthermore, this notebook demonstrates how the rendering of points and shapes can be sped up by using the datashader backend.

The example dataset for image/label rendering can be downloaded here: Visium dataset. Please rename the file to visium.zarr and place it in the same folder as this notebook (or use symlinks to make the data accessible).

1 Single-Scale Images

3 Datashader Support for Shapes and Points

A single-scale image is a simple, single image with values in a grid. On the other hand, a SpatialData object can include multi-scale images that are composed of multiple single-scale images at different scales. All of those single-scale images show the same picture, just at different resolutions (the underlying grids differ). Therefore, one single-scale image can include more details when plotted compared to another single-scale image belonging to the same multi-scale image while having a larger size and higher rendering times.

An image or label can either be single- or multi-scale and the rendering process differs slightly. For a multi-scale image or label, one of the single scales has to be chosen initially in order to get a renderable image which is then treated like a single-scale image. For a single-scale image, one does not have the option to select a scale, but decreasing the resolution in order to increase the runtime is still possible by downsampling the image.

When necessary, the image is rasterized to improve performance. Here, the image is downsampled which leads to a lower resolution. This is especially important when the size of the rendering device is smaller than the size of the image to render. In this case, rendering the full image instead of the rasterized one would not lead to a better result while having longer rendering times. Under the hood, a heuristic using image extent, dpi and size of the rendering device determines the necessity of rasterization.

The user can set image size and dpi with the dpi and figisze parameters of pl.show(). These parameters also have an influence on the rasterization! For example, if an image is automatically rasterized, because its size is larger than that of the rendering device, the rasterization is not performed anymore after the figsize is increased to a value larger than the image size. The reason for this is that dpi and figsize are part of the heuristic that is used to decide if rasterization is necessary.

One can also alter the dpi and figsize parameters in plt.figure() or plt.subplots() which can be seen in the following.

In order to disable the rasterization of an image, one can set scale="full" in pl.render_images() or pl.render_labels(). Note, that depending on the image size, this can lead to long rendering times. In this case, the image size is not large enough to lead to a “too long” runtime. See a more drastic effect of disabling the rasterization in part 2 (the multi-scale image contains a larger image).

Per default, the scale that fits the size of the rendering device best is automatically selected. From there on, the selected scale is treated like a single-scale image (e.g. if necessary, a rasterization step is added to speed up the rendering process).

In the example here: scale4 (the scale with the lowest resolution) was automatically selected.

As always, image size and dpi can be regulated via the dpi and figsize parameters of pl.show(). Those parameters also affect the scale selection!

The example below shows that when choosing a higher dpi, a scale with higher resolution is selected automatically (scale3 in this case). Also, a rasterization step was performed to speed up the performance (just as it would happen with a single-scale image). It is the normal behavior that when the “optimal” scale lies between two existing scales, the one with higher resolution is selected and if necessary, the image is rasterized to speed up the rendering. Else, the resulting resolution could be lower than the “optimal” one.

The same behavior could have been achieved with e.g. dpi=300.

The user can also select a specific scale to be rendered using the scale argument of pl.render_images() or pl.render_labels().

Note, that when a specific scale is selected, no rasterization will be performed, unless: dpi or figsize are specified by the user in pl.show(). This re-enables the rasterization if neccessary.

Below, you can see an example where the scale with the highest resolution was selected but the overall plot should have a dpi of 100. This leads to a drastic rasterization which is computationally demanding, which exemplifies that care should be taken when specifing both scale and dpi/figsize at the same time. Here plotting from a lower scale and leaving the dpi parameter to its default value would have led to plot with comparable image quality but faster rendering time. Note that we plot a cropped version of the data to reduce the notebook execution time.

Setting scale="full" in pl.render_images() or pl.render_labels() will lead to the scale with highest resolution being selected and no rasterization being performed. Depending on resolution/image size this can lead to long rendering times! In this case, we are looking at the largest image in the SpatialData object (“scale0”). Depending on the machine, the rendering might also run into a memory error. Here, scale="scale0" is used to demonstrate high rendering times for images with high resolution.

We create spatialdata objects with a large number of points/shapes to demonstrate the benefits of using datashader to speed up rendering.

Measure runtime of rendering polygons over 5 repeats for different numbers of polygons.

We see that for smaller number of polygons, rendering with matplotlib is faster than datashader. Starting at around 250 polygons, datashader is faster, for the specific hardware configuration this notebook was run on.

Measure runtime of rendering multi-polygons over 5 repeats for different numbers of multi-polygons.

Similar to the Polygons, we see that datashader performs faster starting at around 225 multi-polygons, for the specific hardware configuration this notebook was run on.

For circles, datashader starts to render faster than matplotlib starting from around 250 circles, for the specific hardware configuration this notebook was run on.

For now it seems we’re not achieving a meaningful performance improvement for rendering points, which we should, so we will follow up this issue here: https://github.com/scverse/spatialdata-plot/issues/379 and, once fixed, update this section of the notebook.

Technology focus: SpaceM

Raster data and translations (technical topic)

**Examples:**

Example 1 (python):
```python
import timeit
import warnings

import dask

dask.config.set({"dataframe.query-planning": False})

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import scanpy as sc
import spatialdata as sd
from geopandas import GeoDataFrame
from shapely.affinity import translate
from shapely.geometry import MultiPolygon, Polygon
from spatialdata._core.spatialdata import SpatialData
from spatialdata.models import Image2DModel, Labels2DModel, PointsModel, ShapesModel
import spatialdata_plot

# prevent spatialdata_plot from being considered an unused import
# and thus removed by pre-commits
_ = spatialdata_plot

warnings.filterwarnings("ignore")
```

Example 2 (unknown):
```unknown
sdata = sd.read_zarr("visium.zarr")
sdata
```

Example 3 (unknown):
```unknown
SpatialData object, with associated Zarr store: /ictstr01/home/icb/tim.treis/projects/spatialdata-notebooks/notebooks/examples/visium.zarr
├── Images
│     ├── 'CytAssist_FFPE_Human_Breast_Cancer_full_image': DataTree[cyx] (3, 21571, 19505), (3, 10785, 9752), (3, 5392, 4876), (3, 2696, 2438), (3, 1348, 1219)
│     ├── 'CytAssist_FFPE_Human_Breast_Cancer_hires_image': DataArray[cyx] (3, 2000, 1809)
│     └── 'CytAssist_FFPE_Human_Breast_Cancer_lowres_image': DataArray[cyx] (3, 600, 543)
├── Shapes
│     └── 'CytAssist_FFPE_Human_Breast_Cancer': GeoDataFrame shape: (4992, 2) (2D shapes)
└── Tables
      └── 'table': AnnData (4992, 18085)
with coordinate systems:
    ▸ 'downscaled_hires', with elements:
        CytAssist_FFPE_Human_Breast_Cancer_hires_image (Images), CytAssist_FFPE_Human_Breast_Cancer (Shapes)
    ▸ 'downscaled_lowres', with elements:
        CytAssist_FFPE_Human_Breast_Cancer_lowres_image (Images), CytAssist_FFPE_Human_Breast_Cancer (Shapes)
    ▸ 'global', with elements:
        CytAssist_FFPE_Human_Breast_Cancer_full_image (Images), CytAssist_FFPE_Human_Breast_Cancer (Shapes)
```

Example 4 (unknown):
```unknown
%%time
sdata.pl.render_images("CytAssist_FFPE_Human_Breast_Cancer_lowres_image").pl.show()
```

---

## 

**URL:** https://spatialdata.scverse.org/en/stable/_sources/tutorials/notebooks/notebooks/examples/napari_rois.ipynb

---

## I. Use SpatialData with your data: the SpatialData object. — spatialdata

**URL:** https://spatialdata.scverse.org/en/stable/tutorials/notebooks/notebooks/examples/models1.html

**Contents:**
- I. Use SpatialData with your data: the SpatialData object.
- Contents
- I. Use SpatialData with your data: the SpatialData object.#
- Reading SpatialData .zarr data#
  - The distinction between Zarr, OME-NGFF and the SpatialData format#
  - Compatible .zarr stores#
  - Non-compatible .zarr stores#
    - Example datasets#
  - APIs to read SpatialData .zarr data from disk#
  - APIs to read SpatialData .zarr data from the cloud#

The spatialdata framework has three ways to construct SpatialData objects:

You can read a SpatialData object that has already been saved to .zarr in the SpatialData Zarr format …

You can use the reader functions from spatialdata-io.

You can construct a SpatialData object from scratch using our Python spatialdata APIs …

… using the SpatialData class.

… by extending it with the Incremental IO APIs.

This tutorial is divided into two parts. The first part (this notebook) will discuss all of the above. The second part will discuss how to consuct the basic components of a SpatialData object (images, labels, points, shapes, tables).

Let’s start with a clarification on the storage format.

Zarr is a storage format to save data on-disk or in the cloud in a performant and interoperable way. A Zarr object saved on-disk or in the cloud is referred to as a Zarr store. Effectively a Zarr store is not a file, but a folder containing data and metadata. Zarr is optimized to store tensor data (such as large images).

OME-NGFF is a specification that describes how to structure the storage of bioimaging data and metadata. For instance it defines a community-agreed system for storing multiple resolutions for large images, and to divide them into smaller chunks. It also defines how to specify axes, coordinate systems and coordinate transformations to describe the spatial context of the data. OME-NGFF does not require to save the data to Zarr, but the most used implementation of the specification is in Zarr and is called OME-Zarr.

The SpatialData Zarr format, which is described in our design doc, is an extension of the OME-NGFF specification, which makes use of the OME-Zarr, the AnnData Zarr and the Parquet file formats. We need to use these combination of technologies because currently OME-NGFF does not provide all the fundamentals required for storing spatial omics dataset; nevertheless, we try to stay as close as OME-NGFF as possible, and we are contributing to ultimately make spatial omics support available in pure OME-NGFF.

spatialdata can read SpatialData Zarr data. Practically, this is data that has been previously saved using the spatialdata APIs in Python. Outside Python there are preliminary efforts to make possible to save SpatialData Zarr objects. For instance in R: https://github.com/HelenaLC/SpatialData (not yet ready!).

spatialdata cannot read arbitrary Zarr files, for instance the feature_slice.zarr file in Visium HD data is not a SpatialData Zarr file (we will see how to read Visium HD data later). spatialdata cannot read arbitrary OME-Zarr files (but eventually our aim would be to make every OME-Zarr file compatible).

You can download example SpatialData Zarr files from our documentation, example below.

Filename (spatialdata-sandbox)

visium_associated_xenium_io

(1): From https://www.10xgenomics.com/datasets/visium-hd-cytassist-gene-expression-libraries-of-mouse-intestine

(2): Janesick, A. et al. High resolution mapping of the breast cancer tumor microenvironment using integrated single cell, spatial and in situ analysis of FFPE tissue. bioRxiv 2022.10.06.510405 (2022) doi:10.1101/2022.10.06.510405.

Here is an example of writing an in-memory example SpatialData object to SpatialData and then reading it again.

Remote access of .zarr data is currently only partially supported, see more here: https://github.com/scverse/spatialdata/discussions/526.

If you have raw data from common commercial technologies (e.g. Visium HD or MERSCOPE), you can convert the data easily into the SpatialData Zarr format using the library spatialdata-io.

The visium_hd() function accepts additional parameters, here is for instance an example to load also the CytAssist image and a high resolution microscopy image of the tissue

Please consult the spatialdata-io documentation for a detailed description of all the reader functions and parameters.

Warning! It is important to call .write() and then read the data again after using functions from spatialdata-io. In fact, sometimes the raw data is not stored in a optimized way (e.g. large csv for points and non-chunked, non-multiscale TIFF files for images). In those cases, if you tried to do operations such as viewing the data with napari-spatialdata without first having written and re-read the data, napari would have extremely poor performance and be unusable.

The readers from spatialdata-io offer a good starting point, but sometimes you need a higher degree of customization and composability. In such cases you can create new SpatialData objects from scratch, or extend/modify existing ones.

Tip: if you need some code to get started you can look at the source code for the readers implemented in spatialdata-io.

Let’s see how to use the SpatialData class to construct a SpatialData object. For the moment let’s assume to have a set of images, labels, points, shapes and tables: let’s fetch them out from another SpatialData object. Later we will show how to construct them from scratch.

You can use any name for the elements, as long as they are unique. You can repeat the same element values, like for the points below (on-disk, they will be written in separate objects).

The SpatialData constructor takes as input a dict for each element type. We can also omit some dicts (or even all of them).

Here is a shortcut to create the object from a single dict.

You can also add or remove additional elements (as long as the names are unique).

You can also delete some elements form the in-memory object, or even subset the entire object to a list of elements. Let’s see this:

Finally, let’s write the SpatialData object to disk. If you wish (for instance if you want to free the memory and lazy load the elements), you can read it again (note: currenlty not all the elements support lazy loading, this will be discussed in the second part of this tutorial).

Above, we showed that using the sdata['name'] = element syntax, we can modify an object in-memory after having created it. This is possible also on-disk, as we will show in this section.

Note: these functionalities are, at the time of writing, not released yet in PyPi; nevertheless, the implementation is already fully available at https://github.com/scverse/spatialdata/pull/501.

When we create a SpatialData in-memory, it has no associated Zarr path. Instead, when we write an object to disk, or when we read it, the Zarr store path will be set in the element.

It is possible to remove existing elements, or write new elements, into this Zarr path. Let’s remove one from disk.

As you can see, the element is still available in-memory, but not on-disk.

Let’s now also delete it in-memory.

Similarly we can add new elements.

In practice, these functions allows workflows in which first simpler SpatialData objects are created, and then gradually they are enriched with new elements, for instance new aligned microscopy images or new segmentation masks.

Similarly as with adding new elements, it is possible to update the metadata of existing elements, such as the coordinate transformations, using the following APIs (please consult the documentation for details on how to use them):

write_transformations()

write_consolidated_metadata().

These functions allow workflows that are convenient when registering large datasets, as shown in the notebook “Use landmark annotations to align multiple -omics layers”: you can first save large images to Zarr, load them efficiently, and then try multiple coordinate transformations to perform registration. When you are satisfied with the result you can actually modify the transformation metadata on-disk, without having to modify the large image data.

Use landmark annotations to align multiple -omics layers

II. Use SpatialData with your data: SpatialElements and tables

**Examples:**

Example 1 (python):
```python
from pathlib import Path
from tempfile import TemporaryDirectory

from spatialdata import SpatialData, read_zarr
from spatialdata.datasets import blobs

sdata = blobs()
print(sdata)
print()

tmpdir = TemporaryDirectory().name
f = Path(tmpdir) / "data.zarr"
sdata.write(f)
# 2 equivalent alternatives:
from_disk = read_zarr(f)
from_disk = SpatialData.read(f)
print(from_disk)
```

Example 2 (unknown):
```unknown
SpatialData object
├── Images
│     ├── 'blobs_image': DataArray[cyx] (3, 512, 512)
│     └── 'blobs_multiscale_image': DataTree[cyx] (3, 512, 512), (3, 256, 256), (3, 128, 128)
├── Labels
│     ├── 'blobs_labels': DataArray[yx] (512, 512)
│     └── 'blobs_multiscale_labels': DataTree[yx] (512, 512), (256, 256), (128, 128)
├── Points
│     └── 'blobs_points': DataFrame with shape: (<Delayed>, 4) (2D points)
├── Shapes
│     ├── 'blobs_circles': GeoDataFrame shape: (5, 2) (2D shapes)
│     ├── 'blobs_multipolygons': GeoDataFrame shape: (2, 1) (2D shapes)
│     └── 'blobs_polygons': GeoDataFrame shape: (5, 1) (2D shapes)
└── Tables
      └── 'table': AnnData (26, 3)
with coordinate systems:
    ▸ 'global', with elements:
        blobs_image (Images), blobs_multiscale_image (Images), blobs_labels (Labels), blobs_multiscale_labels (Labels), blobs_points (Points), blobs_circles (Shapes), blobs_multipolygons (Shapes), blobs_polygons (Shapes)

INFO     The Zarr backing store has been changed from None the new file path: /tmp/tmpprm0huw3/data.zarr
SpatialData object, with associated Zarr store: /private/tmp/tmpprm0huw3/data.zarr
├── Images
│     ├── 'blobs_image': DataArray[cyx] (3, 512, 512)
│     └── 'blobs_multiscale_image': DataTree[cyx] (3, 512, 512), (3, 256, 256), (3, 128, 128)
├── Labels
│     ├── 'blobs_labels': DataArray[yx] (512, 512)
│     └── 'blobs_multiscale_labels': DataTree[yx] (512, 512), (256, 256), (128, 128)
├── Points
│     └── 'blobs_points': DataFrame with shape: (<Delayed>, 4) (2D points)
├── Shapes
│     ├── 'blobs_circles': GeoDataFrame shape: (5, 2) (2D shapes)
│     ├── 'blobs_multipolygons': GeoDataFrame shape: (2, 1) (2D shapes)
│     └── 'blobs_polygons': GeoDataFrame shape: (5, 1) (2D shapes)
└── Tables
      └── 'table': AnnData (26, 3)
with coordinate systems:
    ▸ 'global', with elements:
        blobs_image (Images), blobs_multiscale_image (Images), blobs_labels (Labels), blobs_multiscale_labels (Labels), blobs_points (Points), blobs_circles (Shapes), blobs_multipolygons (Shapes), blobs_polygons (Shapes)
```

Example 3 (python):
```python
from spatialdata_io import visium_hd
import spatialdata as sd

# represent the raw data in-memory
sdata = visium_hd('path/to/raw/data')

# write the data to disk
sdata.write(path_write)

# read and print the Zarr data
sdata = sd.read_zarr(path_write)
print(sdata)
```

Example 4 (unknown):
```unknown
sdata = visium_hd(
    path_read,
    load_all_images=True,
    fullres_image_file="Visium_HD_Mouse_Small_Intestine_tissue_image.btf",
)
```

---

## Intro to SpatialData — spatialdata

**URL:** https://spatialdata.scverse.org/en/stable/tutorials/notebooks/notebooks/examples/intro.html

**Contents:**
- Intro to SpatialData
- Contents
- Intro to SpatialData#
- Key terms and data model#
- Load SpatialData .zarr data from disk#
- Explore the Elements of the SpatialData object#
  - Images#
  - Points#
  - Shapes#
  - Tables#

This notebook introduces the core concepts and basic operations in SpatialData using a small subset of a spatial transcriptomics murine liver dataset (Guilliams et al. 2022). We will also introduce essential plotting with the spatialdata-plot companion library.

The purpose of the SpatialData framework is to lay the foundation for methods/pipelines to analyze spatial omics data. It is not intended to analyze data itself, but to provide a common data model and APIs to manipulate spatial omics data. Browse the other tutorials for a demo of how various analysis packages work with SpatialData: see the “External tutorials” section.

SpatialData objects are representations of spatial omics data, which are manipulated with the SpatialData framework. On-disk, these are stored as .zarr stores, which are essentially folders containing data and metadata in a structured, but flexible format.

We can think of a SpatialData object as a container for various Elements. An Element is either a SpatialElement (Images, Labels, Points, Shapes) or a Table. Here is a brief description:

Images: H&E, staining images

Labels: pixel-level segmentation

Points: transcripts locations with gene information, landmarks points

Shapes: cell/nucleus boundaries, subcellular structures, anatomical annotations, regions of interest (ROIs)

Tables: sparse/dense matrices annotating the the SpatialElements or storing arbitrary (non-spatial) metadata. They do not contain spatial coordinates.

We can categorize the SpatialElements into two broad types:

Rasters: Data made up of pixels: including Images and Labels

Vectors: Data made up of points and lines. Polygons are also vectors, since they are a simply a list of connected points. Points and Shapes are elements of this type.

We will see examples of manipulating these below and leave advanced usage in other tutorials.

Glossary for other key terms

Advanced Data Structures part 1 and Advanced Data Structures part 2

Download the example dataset from here and unzip it. You should see a folder with the .zarr extension, which we will set as the data_path to load from disk. You can also use symlinks to make the data_path point to data stored outside the current working directory.

SpatialData objects are stored in the SpatialData Zarr format (find more in our design doc and developer resources), which uses Zarr for on-disk storage. Again, Zarr stores are simply folders containing data and metadata in a standardized, flexible format.

The spatialdata framework has three ways to construct SpatialData objects:

You can read a SpatialData object that has already been saved to .zarr in the SpatialData Zarr format …

… from the cloud (find more here).

You can use the reader functions from spatialdata-io for supported spatial omics platforms (e.g. Visium HD, MERSCOPE, etc.).

You can construct a SpatialData object from scratch using our Python spatialdata APIs …

… using the SpatialData class initializer.

… by adding elements incrementally.

Here below we will simply read a SpatialData object from disk. See the advanced data structures tutorial for technical details and considerations.

Let’s explore each element type and how they are represented:

Images: xarray.DataArray or xarray.DataTree objects respectively for single-scale or multi-scale images

Labels: xarray.DataArray or xarray.DataTree objects containing integer codes for different labels

Points: dask.DataFrame objects containing point coordinates, (lazy version of pandas.DataFrame objects)

Shapes: geopandas.GeoDataFrame objects containing geometric objects like polygons

Tables: anndata.AnnData objects for tabular data with annotations

For advanced manipulation of Elements and how to handle annotations with Tables, see the “SpatialElements and tables” tutorial and the “Tables” tutorial.

Images are represented as xarray.DataArray or xarray.DataTree objects respectively for single-scale or multi-scale images. They will either be 2D (cyx) or 3D (czyx) arrays where the c axis is for channels and the z, y, and x axes are spatial coordinates.

We can access elements using keys e.g. sdata[key], similar to dictionaries.

Images can have multiple scales, which are stored in a pyramid for downsampled representations useful for more efficient visualization and analysis. We can access a single scale using the get_pyramid_levels function, where 0 is the highest resolution, 1 is downsampled by a factor of (usually 2), 2 is downsampled by another factor (usually 2, with respect to the previous scale), etc.

In this case, our image has 2 scales. Let’s access the highest resolution image.

To view image properties such as axes and channel names, SpatialData provides some helper functions. More helper functions can be found in the API page.

Here we see that our image only has one channel for DAPI staining.

Let’s use spatialdata-plot to show the image (DAPI staining for nuclei).

Points are represented as dask.DataFrame objects containing point coordinates, (lazy version of pandas.DataFrame objects). By lazy-loading the dataframe, we can reduce memory usage and only loading in-memory for computations.

For spatial transcriptomics datasets measuring single-molecules, coordinates are stored in columns x and y (optionally z for 3D) and have an additional column annotating gene identity.

Points instances can be in 2D or 3D though some operations, such as rasterize(), or visualization operations currently do not support the 3D component.

We can easily convert the dask.DataFrame to a pandas.DataFrame so it is easier to work with. Note that this will load the entire object into memory. If the data is large you can used directly the dask APIs for the manipulation of the dataframe.

1153548 rows × 3 columns

Let’s visualize the points. Note that plotting automatically switches from matplotlib to datashader when the number of points is large, ensuring performant rendering. As you can see below, it will be more useful to plot subsets of transcripts, such as specific genes.

Let’s plot the transcripts colored by gene. We can also use the groups argument to plot transcripts for a subset of genes.

If the color column has many unique values (e.g. 1000s of genes), plotting will slow down dramatically.

Shapes are represented as geopandas.GeoDataFrame objects containing geometric objects like polygons. For a comprehensive guide on working with geopandas.GeoDataFrame objects, please refer to the geopandas documentation.

3375 rows × 1 columns

Annotated matrices are represented as anndata.AnnData objects. Ingested datasets will usually have a table located at sdata['table'] for a count/abundance matrix. This enables downstream analysis with tools like Scanpy, scVI, etc.

For different spatial technologies this quantifies:

transcriptomics: transcript counts;

spatial proteomics: marker abundances;

slide-based assays: spot/grid abundances.

For more advanced usage such as multi-table annotations and joining, see the Tables page.

Here is an example of plotting numerical information on the cells (“Hal” gene expression).

Now is an example of plotting categorical information (cell types).

Let’s visualize all the layers together. We can easily chain the operations to render multiple Elements overlayed on top of each other in the same plot.

Given a single-modal or multi-modal dataset, spatial queries allow to retrieve all the spatial elements and instances that are within a given rectangular window or polygonal shape.

For the purpose of this tutorial, our dataset is conveniently aligned to a single coordinate system global.

For advanced usage of coordinate systems and transformations see the Transformations notebooks, for a more in-depth look at query operations, see the Spatial Queries notebook.

Bounding box query subsets a given SpatialData object within a rectangular window. We can get the bounds of the dataset to help define min/max coordinates.

To perform a bounding box query, we provide the axes, min/max coordinates, and the target coordinate system for the bounding box coordinates.

Similarly, we can perform a polygon query by using a shapely.Polygon object and passing the target coordinate system.

Currently, the cropped SpatialData object only exists in memory. Let’s save it by writing it to disk in a new .zarr store.

It is not recommended to modify this in place. For more information on incremental reading and writing of SpatialData objects, see more here.

Let’s say we want to add a new element to our cropped SpatialData object. For example, we can subset the nucleus boundaries to only include a single cell type, cholangiocytes and save it as a new element. First retrieve the cell type annotations from the table.

Slice the nucleus boundaries to only include cholangiocytes and save it as a new element.

Note that sdata[‘cholangiocytes’] only exists in-memory until we explicity write it to disk with crop_sdata2.write_element(). Let’s do that now.

Congratulations! Now you know the basics of SpatialData and how to use the core APIs. Check out the other tutorials for more advanced usage, integrated packages, and technology-specific examples. In particular, the section “External tutorials” will link to analysis notebooks, available in third-party libraries that use SpatialData objects as a data model.

Transformations and coordinate systems

**Examples:**

Example 1 (unknown):
```unknown
import spatialdata as sd
import spatialdata_plot  # noqa: F401
```

Example 2 (unknown):
```unknown
data_path = "mouse_liver.zarr"
sdata = sd.read_zarr(data_path)
sdata
```

Example 3 (unknown):
```unknown
SpatialData object, with associated Zarr store: /Users/macbook/embl/projects/basel/spatialdata-sandbox/mouse_liver/data.zarr
├── Images
│     └── 'raw_image': DataTree[cyx] (1, 6432, 6432), (1, 1608, 1608)
├── Labels
│     └── 'segmentation_mask': DataArray[yx] (6432, 6432)
├── Points
│     └── 'transcripts': DataFrame with shape: (<Delayed>, 3) (2D points)
├── Shapes
│     └── 'nucleus_boundaries': GeoDataFrame shape: (3375, 1) (2D shapes)
└── Tables
      └── 'table': AnnData (3375, 99)
with coordinate systems:
    ▸ 'global', with elements:
        raw_image (Images), segmentation_mask (Labels), transcripts (Points), nucleus_boundaries (Shapes)
```

Example 4 (unknown):
```unknown
sdata["raw_image"]
```

---

## 

**URL:** https://spatialdata.scverse.org/en/stable/_sources/tutorials/notebooks/notebooks/examples/technology_visium.ipynb

---

## 

**URL:** https://spatialdata.scverse.org/en/stable/_sources/tutorials/notebooks/notebooks/examples/technology_visium_hd.ipynb

---

## 

**URL:** https://spatialdata.scverse.org/en/stable/_sources/tutorials/notebooks/notebooks/examples/transformations_advanced.ipynb

---

## Use landmark annotations to align multiple -omics layers — spatialdata

**URL:** https://spatialdata.scverse.org/en/stable/tutorials/notebooks/notebooks/examples/alignment_using_landmarks.html

**Contents:**
- Use landmark annotations to align multiple -omics layers
- Contents
- Use landmark annotations to align multiple -omics layers#
- Loading the data#
- Adding landmark annotations#
- Finding the affine similarity transformation#
  - Aligning the images#
  - Aligning the rest of the elements#
  - Saving the landmarks and the alignment back to Zarr#

We will align a Xenium and a Visium datasets for a breast cancer dataset.

load the data from Zarr;

add landmark annotations to the data using napari;

find an affine similarity transformation that aligns the data.

You can download the data from here: Xenium dataset, Visium dataset. Please rename the files to xenium.zarr and visium.zarr and place them in the same folder as this notebook (or use symlinks to make the data accessible).

Technical Note: this notebook is routinely executed as part of our continuous integration system. As shown above, the landmark locations are already included in the SpatialData object. We will now remove these landmark points and demonstrate how to save them at the end of the notebook.

Let’s visualize the data with napari.

Note: we are working with the napari developers to improve performance when visualizing large collections of geometries. For the sake of this example let’s just show the Xenium and Visium images.

Here is a screenshot of the napari viewer. The images are not spatially aligned.

Let’s add some landmarks annotations using napari. We will add 3 landmarks to the Visium image to mark recognizable anatomical structures. We will then add, 3 landmarks to the Xenium image to the corresponding anatomical structures, in the same order. One can add more than 3 landmarks per image, as long as the order match between the images.

This is the procedure to annotate and save the landmark locations (shown in the GIF):

open napari with Interactive() from napari_spatialdata

create a new Points layer in napari

(optional) rename the layer

(optional) change the color and points size for easier visualization

click to add the annotation point

(optional) use the napari functions to move/delete points

Since we have more than 1 SpatialData object open in the viewer, we need to link the new layer to the SpatialData object it should be added to. Select both the new layer and a layer already linked to a SpatialData object and press Shift + L. A message will pop up stating layer linked to ... indicating success of linking the new layer to SpatialData object.

save the annotation to the SpatialData object by pressing Shift + E (if you called Interactive() passing multiple SpatialData objects, the annotations will be saved to one of them).

For reproducibility, we hardcoded in this notebook the landmark annotations for the Visium and Xenium data. We will add them to the respective SpatialData objects, both in-memory and on-disk, as if they were were saved with napari.

We will now use the landmarks to find a similarity affine transformations that maps the Visium image onto the Xenium one.

To apply the transformation to the Visium data, we will use the align_elements_using_landmarks function. This function internally calls get_transformation_between_landmarks and adds the transformation to the SpatialData object. It then returns the same affine matrix.

More specifically, we will align the image CytAssist_FFPE_Human_Breast_Cancer_full_image from the Visium data onto the morphology_mip image from the Xenium data. Both images live in the "global" coordinate system (you can see this information by printing xenium_sdata and visium_sdata). The images are not aligned in the "global" coordinate system, and we want them to be aligned in a new coordinate system called "aligned".

Now the Visium and the Xenium images are aligned in the aligned coordinate system via an affine transformation which rotates, scales and translates the data. We can see this in napari.

Note: the above operation doesn’t modify the data, but it just modifies the alignment metadata which define how elements are positioned inside coordinate system. Both images are mapped to the global coordinate system (in which they are not aligned) and in the aligned coordinate system, where they overlap. In napari you can choose which coordinate system to visualize.

So far we mapped the Visium image onto the Xenium image in the aligned coordinate system. The rest of the elements are still not aligned. To correct for this we will append the affine transformation calculated above to each transformation for each elements.

Note: this handling of transformation will become more ergonomics in the next code release, removing the need to manually append the transformation as we are doing below. We will update this notebook with the new approach.

Let’s visualize the result of the alignment with napari.

We will now save the landmark points and the transformations of the other elements to disk. First we write the elements to disk and then the transformations.

Notice that these are both lightweight operations because the two sets of landmark points are small, and when saving the transformation of the other elements we are modifying the objects metadata, not transforming the actual data. This is useful when dealing with large images and when one may need to reiterate multiple steps of landmark-based alignment in order to improve the spatial agreement of the alignment.

Annotating regions of interest with napari

I. Use SpatialData with your data: the SpatialData object.

**Examples:**

Example 1 (unknown):
```unknown
import numpy as np
import spatialdata as sd

import spatialdata_plot  # noqa: F401
```

Example 2 (unknown):
```unknown
xenium_sdata = sd.read_zarr("xenium.zarr")
xenium_sdata
```

Example 3 (unknown):
```unknown
SpatialData object, with associated Zarr store: /mnt/repos/spatialdata-sandbox/xenium_rep1_io/data.zarr
├── Images
│     ├── 'morphology_focus': DataTree[cyx] (1, 25778, 35416), (1, 12889, 17708), (1, 6444, 8854), (1, 3222, 4427), (1, 1611, 2213)
│     └── 'morphology_mip': DataTree[cyx] (1, 25778, 35416), (1, 12889, 17708), (1, 6444, 8854), (1, 3222, 4427), (1, 1611, 2213)
├── Points
│     └── 'transcripts': DataFrame with shape: (<Delayed>, 8) (3D points)
├── Shapes
│     ├── 'cell_boundaries': GeoDataFrame shape: (167780, 1) (2D shapes)
│     └── 'cell_circles': GeoDataFrame shape: (167780, 2) (2D shapes)
└── Tables
      └── 'table': AnnData (167780, 313)
with coordinate systems:
    ▸ 'global', with elements:
        morphology_focus (Images), morphology_mip (Images), transcripts (Points), cell_boundaries (Shapes), cell_circles (Shapes)
```

Example 4 (unknown):
```unknown
visium_sdata = sd.read_zarr("visium.zarr")
visium_sdata
```

---

## 

**URL:** https://spatialdata.scverse.org/en/stable/_sources/tutorials/notebooks/notebooks/examples/models2.ipynb

---

## 

**URL:** https://spatialdata.scverse.org/en/stable/_sources/tutorials/notebooks/notebooks/examples/models1.ipynb

---

## Transformations and coordinate systems — spatialdata

**URL:** https://spatialdata.scverse.org/en/stable/tutorials/notebooks/notebooks/examples/transformations.html

**Contents:**
- Transformations and coordinate systems
- Contents
- Transformations and coordinate systems#
- Image#
- Segmentation mask (as labels)#
- Shapes (here, polygons)#
- Transformations and coordinate systems#
- Various transformations#
  - MapAxis#
  - Affine#

In this notebook, we will describe some usage principles for transformations and coordinate systems in spatialdata.SpatialData.

Please download the data from here: mouse_liver dataset and adjust the variable containing the location of the .zarr file.

This SpatialData object consists of the following elements (among others):

some nucleus boundaries

Let’s inspect the image’s elements.

We can either plot these separately or overlay them.

In the repr printed above, you can already see that the SpatialData object contains information on coordinate systems.

Specifically, each element can be aligned to one (or more) coordinate systems via a coordinate transformation (e.g. a translation or an affine transformation). See the figure.

with the current implementation coordinate transformations can only be specified between elements (left side of the figure) and coordinate systems (right side of the figure); they cannot be specified between elements, between coordinate systems, or between coordinate systems and elements.

if the coordinates in the intrinsic coordinate system of an element (what is called “pixel” coordinate system above) are identical to the coordinates in the coordinate system the element is located, then the element will be mapped to that cooordinate system using an Identity() transformation.

Examples (shown in the figures below):

if you have one image and a set of points and the data is already aligned to each other (i.e. pixels and points coordinates corresponds without requiring transformations), then the configuration will be to have one coordinate system (the default name when it is not specified is called global, and two Identity transformations, each mapping one element to the common coordinate system.

if you have two sets of images and two sets of points, where the image 1 is alreaedy aligned to the points 1, and the image 2 is already aligned to the points 2, then a way to represent the data is to have two coordinate systems, for instance named sample1 and sample2, and where all the 4 transformations are Identity.

finally suppose to have an image and points already aligned to the sample1 coordinate system, as explained above, but now to have also a new image to align to sample 1 that is 2 times larger (in terms of pixels). We can align it using a Scale transformations.

Notes: in the example aboves there were no rotations, nor translation (in particular the origin of all the images and points were identical); in the rest of the notebook we will examine more elaborate examples.

After this small theoretical introduction, let’s go back to our code example. There are 3 elements aligned to the global coordinate system:

raw_image: the raw DAPI image.

segmentation_mask: the cell segmentation mask (raster data).

nucleus_boundaries: the cell segmentation as polygons (vector data).

global is the default coordinate system that is added at the parsing stage, if no other transformation is specified. We can also expect that they are all spatialdata.transformations.Identity transformations. Let’s print the availale coordinate systems in the SpatialData object and the transformations.

Now that we understood what a transformation and a coordinate system are, let’s see how we can use them.

Let’s start by creating a new transformation, a simple spatialdata.transformations.Scale. This transformation will scale the "y" axis by a factor of 2.

Note that our APIs allow us to apply and visualize transformations to raster and vector, with the same function call.

Let’s now explore various transformations available in SpatialData.

The spatialdata.transformations.MapAxis transformation can be used to permute the axis of the elements.

The spatialdata.transformations.Affine transformation can be used to apply an affine transformation to the elements. Let’s start with a rotation of 30 degrees (i.e. \(\pi / 6\) radians).

The spatialdata.transformations.Translation transformation can be used to apply a translation to the element.

The spatialdata.transformations.Sequence transformation class can be used to compose transformations. This class allows to compose multiple transformations and it can be used even when the axes do not strictly match (for example here we are combining the affine rotation, defined for the ('x', 'y') axes, with the scale, defined for the ('y') axis).

We can also visualize the resulting affine matrix of the transformation.

As shown before, transformations can be applied to various elements without the constraint that the axes must match. For example, a spatialdata.transformations.Scale transformation over axis "y" can be applied both to shapes ('x', 'y') and to images ('c', 'y', 'x').

Most of the transformations also have an inverse method that returns the inverse transformation. If composed, they effectively cancel each other out.

Here are some important clarifications to make to avoid sources of confusion.

When using APIs such as transform(), rasterize() and transform_to_data_extent() (all shown below), we may get a misalignment of half-pixel magnitude. We identified the root of the problem and we will make a fix in one of the next releases.

When adding/remove coordinate transformations as we showed above, we are not modifying the actual data, but just some lightweight metadata. For instance, if you add a rotation transformation to an image, the image data will not get rotated. If you want, you can call the spatialdata.transform() function to actually create a new image object with the rotated data.

Generally, applying a transformation to raster data is not recommended, and it is instead preferred to:

leave the data as it is, and let downstream methods handle the transformation. An example of this is in spatialdata-plot and napari-spatialdata; in these libraries we never call transform() and rather delegate the task of transforming the data to matplotlib and napari, by passing to them the raw data and the transformation metadata.

transform (or inverse-transform) the vector data: vector data is lighter than raster data, so transforming it is generally preferred. An example of this is in the query APIs of spatialdata, where we want to crop an image based on an input region from a different coordinate system. To do so we do not transform the images to the query coordinate system, but rather we inverse-transform the query region to the image (“pixel”) space, and perform the query on the raw untransformed image.

Spatial query/subsampling

**Examples:**

Example 1 (python):
```python
import math

import matplotlib.pyplot as plt
import spatialdata
import spatialdata_plot  # noqa: F401
from spatialdata.transformations import (
    Affine,
    MapAxis,
    Scale,
    Sequence,
    Translation,
    get_transformation,
    set_transformation,
)
```

Example 2 (unknown):
```unknown
sdata = spatialdata.read_zarr("./mouse_liver.zarr")

print(sdata)
```

Example 3 (unknown):
```unknown
SpatialData object, with associated Zarr store: /Users/macbook/embl/projects/basel/spatialdata-sandbox/mouse_liver/data.zarr
├── Images
│     └── 'raw_image': DataTree[cyx] (1, 6432, 6432), (1, 1608, 1608)
├── Labels
│     └── 'segmentation_mask': DataArray[yx] (6432, 6432)
├── Points
│     └── 'transcripts': DataFrame with shape: (<Delayed>, 3) (2D points)
├── Shapes
│     └── 'nucleus_boundaries': GeoDataFrame shape: (3375, 1) (2D shapes)
└── Tables
      └── 'table': AnnData (3375, 99)
with coordinate systems:
    ▸ 'global', with elements:
        raw_image (Images), segmentation_mask (Labels), transcripts (Points), nucleus_boundaries (Shapes)
```

Example 4 (unknown):
```unknown
sdata.pl.render_images().pl.show()
```

---

## 

**URL:** https://spatialdata.scverse.org/en/stable/_sources/tutorials/notebooks/notebooks/examples/technology_spacem.ipynb

---

## Technology focus: MIBI-TOF — spatialdata

**URL:** https://spatialdata.scverse.org/en/stable/tutorials/notebooks/notebooks/examples/technology_mibitof.html

**Contents:**
- Technology focus: MIBI-TOF
- Contents
- Technology focus: MIBI-TOF#
- Loading the data#
- Visualise the data#
  - Color the segmentation masks by a categorical variable#

This notebook will present a rough overview of the plotting functionalities that spatialdata implements for Visium data.

Please download the data from here: MIBI-TOF dataset and adjust the variable containing the location of the .zarr file.

We’re going to create a naiive visualisation of the data, overlaying the segmented cells and the tissue images. For this, we need to load the spatialdata_plot library which extends the sd.SpatialData object with the .pl module.

We can see that the data contains three coordinate systems (point8, point16 and point23) with image and cell segmentation information each. When giving no further parameters, one panel is generated per coordinate system with the members that have been specified in the function call. While it is hard to see, the cell labels overlay the tissue image nicely. To better show this, we will plot the data on individual ax objects.

However, the segmentation masks are all shown in random colors since we have not provided any information on what they should encode. Such information can be found in the Table attribute (which is an anndata.AnnData table) of the SpatialData object,either in the data itself or the obs attribute.

To use this information in our plot, we provide the column-name to be used for the color-enocoding to color in render_labels(). Here, spatialdata-plot automatically differentiates between categorical and numerical columns. Furthermore, we subset the data to only one coordinate system.

Technology focus: 10x Genomics Visium

Technology focus: MERFISH

**Examples:**

Example 1 (unknown):
```unknown
mibitof_zarr_path = "./mibitof.zarr"
```

Example 2 (unknown):
```unknown
import spatialdata as sd
import spatialdata_plot  # noqa: F401

mibitof_sdata = sd.read_zarr(mibitof_zarr_path)
mibitof_sdata
```

Example 3 (unknown):
```unknown
SpatialData object, with associated Zarr store: /Users/macbook/embl/projects/basel/spatialdata-sandbox/mibitof/data.zarr
├── Images
│     ├── 'point8_image': DataArray[cyx] (3, 1024, 1024)
│     ├── 'point16_image': DataArray[cyx] (3, 1024, 1024)
│     └── 'point23_image': DataArray[cyx] (3, 1024, 1024)
├── Labels
│     ├── 'point8_labels': DataArray[yx] (1024, 1024)
│     ├── 'point16_labels': DataArray[yx] (1024, 1024)
│     └── 'point23_labels': DataArray[yx] (1024, 1024)
└── Tables
      └── 'table': AnnData (3309, 36)
with coordinate systems:
    ▸ 'point8', with elements:
        point8_image (Images), point8_labels (Labels)
    ▸ 'point16', with elements:
        point16_image (Images), point16_labels (Labels)
    ▸ 'point23', with elements:
        point23_image (Images), point23_labels (Labels)
```

Example 4 (unknown):
```unknown
mibitof_sdata.pl.render_images().pl.render_labels().pl.show()
```

---

## Technology focus: Xenium — spatialdata

**URL:** https://spatialdata.scverse.org/en/stable/tutorials/notebooks/notebooks/examples/technology_xenium.html

**Contents:**
- Technology focus: Xenium
- Contents
- Technology focus: Xenium#
- Loading the data#
- Plotting the images#
- Exploring the multimodal segmentation#
- Plotting the gene expression data#

This notebook will present an overview of the plotting functionalities of the spatialdata framework, in the context of a Xenium dataset.

Other notebooks, focused on data manipualtion, are also available for Xenium data:

Alignment of a Xenium and Visium datasets (this is one of the reproducibility notebooks for the analysis of our paper) notebook

Workflow showing saving annotations in Xenium Explorer and accessing them in SpaitalData, and viceversa notebook. Tutorial from Quentin Blampey.

A reader for Xenium data is available in spatialdata-io. We used it to parse and convert to Zarr a Xenium dataset of Human Lung Cancer.

You can download the data from the link above, or from this convenience python script and convert it to spatialdata format with this script, rename the .zarr store to xenium.zarr and place it in the current folder (in alternatively you can use symlinks to make the data visible).

The dataset used in this notebook is the latest Xenium Multimodal Cell Segmentation extension of the Xenium technology, available for data processed using Xenium Analyzer version 2.0.0 and when Cell Segmentation Kit was used. Nevertheless, the xenium() reader supports all the Xenium versions.

The datasets contains 2 large microscopy image, represented as a multiscale, chunked image; the first one, he_image is the H&E image of the tissue, stained post-Xenium measurement, and the morphology_focus image which consists of the image of the tissue used for the Xenium experiment.

Furthermore, it also contains label images, that are the segmentation masks of cells or nuclei (cell_labels and nucleus_labels respectively).

Let’s visualize the images.

We can also crop and visualize a smaller region to appreciate morphological differences measured by the two modalities, together with the cell segmentation mask. Spatial cropping is introduced in a dedicated notebook in the documentation.

Let’s visualize the 4 channels that are used, for this dataset, for computing the cell segmentation. This is specific for datasets profiled using the Cell Segmentation Kit and processed with the Xenium Analyzer >= 2.0.0.

With SpatialData we can also plot gene expression data on top of the images. We can plot the expression of a single gene, or the expression of multiple genes. To showcase different functionalities, we will use the cell_circles Shapes element to overlay gene expression over the image, instead of the raster labels showed above.

Let’s first normalize and select highly variable genes.

We can also assign the table to a different region, in order to overlay the gene expression for the specified region. SpatialData stores the information of which region is the table in the following places:

in sdata.tables[<table_name>].uns["spatialdata_attrs]["region"] it stores the regions that the table is annotating.

The name of the region is stored under sdata.tables[<table_name>].obs["region_key"].

We can use a utility function to modify that information, and hence plot the gene expression for a different shapes.

Finally, we can also plot transcript locations, together with the same layers selected as before.

Technology focus: Visium HD

Technology focus: SpaceM

**Examples:**

Example 1 (unknown):
```unknown
%load_ext jupyter_black
%load_ext autoreload
%autoreload 2
```

Example 2 (unknown):
```unknown
xenium_path = "./xenium_2.0.0.zarr"
```

Example 3 (unknown):
```unknown
%%time
import spatialdata as sd
import spatialdata_plot  # noqa: F401

sdata = sd.read_zarr(xenium_path)
sdata
```

Example 4 (unknown):
```unknown
CPU times: user 2.38 s, sys: 518 ms, total: 2.89 s
Wall time: 3.59 s
```

---

## 

**URL:** https://spatialdata.scverse.org/en/stable/_sources/tutorials/notebooks/notebooks/examples/speed_up_illustration.ipynb

---

## Technology focus: Visium HD — spatialdata

**URL:** https://spatialdata.scverse.org/en/stable/tutorials/notebooks/notebooks/examples/technology_visium_hd.html

**Contents:**
- Technology focus: Visium HD
- Contents
- Technology focus: Visium HD#
- Challenges in plotting the data#
  - Data dimensions#
  - Raster vs vector data representation#
  - The data representation is flexible#
- Loading the data#
- Plotting the images#
- Plotting the gene expression data#

In this notebook, we will present an overview of the plotting functionalities of the spatialdata framework in the context of a Visium HD dataset.

Before showing the code, here is are some short considerations on the challenges that arise when handling and plotting Visium HD data, and how we provide methods to address them within the spatialdata framework.

Let’s first have a quick recap of the data dimensions on hand.

The Visium HD capture location area is 6.5mm x 6.5mm in size.

The smallest capture locations (bins) are 2µm x 2µm, leading to up to around 10.5 million bins per dataset.

In the dataset used in this notebook, around 20000 genes are considered.

The data is very sparse. In the dataset used in this notebook, only around 5.5 million of the bins are actually covering parts of the tissue where gene expression is detected. Even within these bins, most of the genes are not expressed (more on this below).

The bins are arranged in a 3250 x 3250 regular grid, so a natural way to represent the data would be as an image. Nevertheless, due to large number of genes, using a purely raster representation is not feasible. In fact, assuming using a uint8 data type (1 byte) for recording, for each bin, a number from 0 to 255, rasterizing the full data would require 3250 x 3250 x 19059 = 187 GBs!

A more memory-efficient approach, that we adopt, is to decouple the spatial locations and the gene expression information:

spatial locations are represented as vector geometries (squares (default), circles or points) and are at most around 10.5 million;

gene expression information is stored as a AnnData table with sparse compressed representation (compressed sparse rows by default); in this dataset there are around 130 million non-zero entries.

For the current dataset, assuming 1 byte per table entry, this would require around 130 MB of memory, much less than the upper limit 187 GB.

As we said above, we represent Visium HD data as a combination of squares and AnnData tables with a compressed sparse rows matrix. Nevertheless, there are cases where the user may have specific need for a data representation over the other; here is a list of examples of what spatialdata offers.

The compressed sparse rows matrix representation efficiently accesses all the genes expressed in a particular bin; there are cases where one wants to go the other way around and efficiently access all the locations expressing a particular gene. The AnnData API tocsc() allows switching to a compressed sparse column representation.

Raster vs vector representation. We explained above that a fully rasterized version of the data is not memory efficient; nevertheless, if the user just wants to visualize a small number of genes, the memory impact would be small. In such cases, visualizing with raster objects is generally much more performant than visualizing shapes and geometries. Thanks to the function rasterize_bins(), we can construct a lazy image that computes a rasterization on-demand, bridging the benefit of our lightweight vector data representation and in-memory raster representation. As we will explain, the rasterize_bins() produces a raster image that is aware of the coordinate transformations, so no matter the bin size considered, the data is always aligned with the high-resolution H&E image.

We will show all of this below.

A reader for Visium HD data is available in spatialdata-io. We used it to parse and convert to Zarr a Visium HD dataset of a Mouse Small Intestine (FFPE).

We provide the already-converted Zarr data available for download here.

Please download the data, rename the .zarr store to visium_hd.zarr and place it in the current folder (in alternative you can use symlinks to make the data visible).

A note on data loading. The data requires ~10 seconds to load because, while we support the lazy representation of images, labels, and points, the shapes, geometries, and annotation tables are currently not represented lazily. This is one of the first spatial omics datasets that reaches a scale for which this is required. We will make a new release to allow for lazy representation also of these data types. See the discussion here https://github.com/scverse/spatialdata/issues/293#issuecomment-1657290681.

The dataset contains 1 large microscopy image, represented as a multiscale, chunked image, two explicit downscaled versions of it, and one CytAssist image.

Also, the image dataset contains the data at the highest resolution (2µm bins) and two downsampled (binned) versions of it, which have respectively bin sizes of 8µm and 16µm.

Let’s visualize the images.

Let’s plot the same range for the 2 images; to achieve this we first compute the extent of the first image with spatialdata.get_extent() and then crop the second data using the spatialdata query APIs.

Please note that setting the plotting lim (ax.set_xlim(), …) after plotting may lead to lower image quality because the data is plotted at the optimal resolution for the full extent, but then a portion of it is zoomed in.

Let’s focus the visualization on a smaller region so we can appreciate the better resolution of the first image. Here, we create cropped versions of the SpatialData objects on the fly using an anonymous function.

Let’s plot the bins colored by gene expression. For now, we will use the largest bin size. Later in the notebook, we will make plots using the two smaller bin sizes on a cropped version of the data.

We will first plot the data as they are natively represented (squares), then show how to efficiently plot a rasterized version using rasterize_bins().

The following code plots the data where the bins are represented as vector geometries.

Let’s now pre-compute a lazy-rasterized version of the data using rasterize_bins(). This operation takes just a few seconds and unlocks very fast on-demand channel-wise rasterization.

This produces lazy image objects that can be accessed gene-wise exceptionally efficiently.

Importantly, these objects should not be computed as a whole, because this would lead to the unnecessary computation of hundreds of GB of memory.

Here is an example of how to plot the rasterized data. Please pay attention to setting scale="full"; this is essential. If it is not set, spatialdata-plot will try to re-rasterize the data to fit the canvas size and try to compute the whole object.

As you can see below, we can plot the 2µm bins very performantly, which would not be possible with the matplotlib based approach shown before.

Note: when we plot the full data below the plot appears as uniformly violet. This happens because the data is very sparse and the bins are too small for the target figure size; since most of the non-zero bins are 1s the final interpolated colors are very close to the zero value and difficult to see.

change the limits of the plot to show a portion of the data to avoid interpolation artifacts

plot a binary mask of the full data to avoid the interpolated data to be to close to 0.

As a final not on the on-the-fly rasterization approach. Please, by looking at the corners of the last plot, notice how the data is on a grid that is actually sligthly rotated. The advantage of using rasterize_bins() is that the produced object contains the coordinate transformations necessary to align (rotation and scale) the rasterized data together with the high-resolution images.

Let’s crop the data and make plots for all the bin sizes.

Notice how a Moiré pattern is visible. This is due to the fact that the grid is not axis-aligned but presents a small rotation. A solution is to switch to datashader as a backend (which is enabled by default when the number of geometries is large). This will create some artifacts (bins of different sizes, some “holes” in the plot), but generally is expected to mitigate the effects as opposed the plot above.

The data present a lot of sparsity. Let’s remake the plots above by visualizing only the non-zero entries and using the full-resolution image as a background.

We will do this by modifying the viridis colormap so that 0 is plotted as transparent. Let’s also truncate the viridis colormap so that the highest value is colored green and not yellow since green has a better contrast against the pink of the H&E microscopy image.

Let’s make a zoomed version of the plot for the 2µm bins to better visualize them. Please notice that we pass method='matplotlib' as currently this is required in order to visualize the background as transparent by means of the modified colormap.

As you can see the 8µm bins are convenient for looking at gene expression distribution from a broad perspective (same for the 16µm bins, where some resolution can be sacrificed in exchange for a faster visualization). On the other hand, the 2µm bins allow to precisely locate the expressed genes in the tissue.

Let’s now color the 16µm bins by cluster identity. Let’s reuse the clusters gene_expression_graphclust computed from 10x Genomics and available with the raw data from the 10x Genomics website.

Let’s merge the data.

Let’s plot the clusters on one of the data crops we used before.

To conclude the example here is a screenshot of napari-spatialdata used to visualize the data on 16µm bins. Currently napari’s performance is not optimized for the visualization of large collections of polygonal data (we are working on improving this together with the napari developers); this warning is displayed as a tooltip when the user hovers the mouse above the warning symbols in the bottom left of the window.

One way to improve the performance is to convert the polygonal data to simpler vector representations, such as circles or points. This can be achieved via the to_circles() and get_centroids() spatialdata APIs. But a better approach is to switch to a raster-based visualization.

To overcome the above limitations, you can proceed with the on-demand rasterization approach that we explained above by simply selecting the rasterized_002um, rasterized_008um, and rasterized_002um layers. Here are two animations showing this approach.

The first shows the equivalence between the vector shapes (circles) and the rasterized version, in this case using the 16µm bins data.

The second showcases the perfomane of the viewer on the 2µm bins data, using the rasterize_bins() approach.

Below is the code to reproduce the rasterize_bins() visualization in napari-spatialdata. In the example we show how to use the viridis colormap with transparent background, so we can see the bins overlay to images.

Finally, below is shown how to change the contrast limits in a layer in napari, useful to have better control on the colormap. You need to right click on the slider.

Technology focus: CosMx

Technology focus: Xenium

**Examples:**

Example 1 (unknown):
```unknown
%load_ext jupyter_black
%load_ext autoreload
%autoreload 2
```

Example 2 (unknown):
```unknown
visium_hd_zarr_path = "./visium_hd.zarr"
```

Example 3 (unknown):
```unknown
%%time
import spatialdata as sd
import spatialdata_plot  # noqa: F401

sdata = sd.read_zarr(visium_hd_zarr_path)
sdata
```

Example 4 (unknown):
```unknown
# let's make the var names unique; this improves performance in accessing the tabular data and is necessary to be able to plot the data
for table in sdata.tables.values():
    table.var_names_make_unique()
```

---

## Working with annotations in SpatialData — spatialdata

**URL:** https://spatialdata.scverse.org/en/stable/tutorials/notebooks/notebooks/examples/tables.html

**Contents:**
- Working with annotations in SpatialData
- Contents
- Working with annotations in SpatialData#
- Introduction#
- Store annotations in a SpatialElement#
  - Labels#
  - Shapes (circles, polygons/multipolygons)#
  - Points#
  - Images#
- Store annotations with AnnData tables#

The spatialdata framework supports both the representation of SpatialElements (images, labels, points, shapes) and of annotations for these elements. As we will explore in this notebook, some types of SpatialElements can contain some annotatoins within themselves, but the general approach we take is to represent SpatialElements and annotations in separate objects, which allows or more granular control and composability.

For storing annotations we rely on the AnnData data structure, and we refer to this object also with the term table.

In this notebook we will show the following:

• Introduction • Store annotations in a SpatialElement • Labels • Shapes (circles, polygons/multipolygons) • Points • Images • Store annotations with AnnData tables • Table metadata (annotation targets) • Retrieving annotations with get_values() • Where to store the annotation • Operations on tables • Find which elements a table is annotating • Change the annotation target of table • Construct a table annotating 0 SpatialElements • Construct a table annotating 1 or more SpatialElements • Performing SQL like joins • A note on joins • A use case for table

We will consider an example datasets, blobs, which contains a copy for each type of SpatialElement we support.

Labels object cannot contain annotations within themselves; instead, a table is needed for that. Let’s see how to compute their indices.

2D and 3D labels have respectively dimensions ('y', 'x') and ('z', 'y', 'x'). Given a labels object, the instances are defined by all the pixels whose value is equal to a particular index. In order to identify the indices one can therefore compute the unique values in the labels object (for a multiscale labels the largest resolution should be considered). This is conveniently done by the private function _get_unique_label_values_as_index(); in one of the next releases we will include this function as a special case of the get_values() function, discussed later in the notebook.

Here we show how to use this function to identify the indices of the instances encoded by the labels object, and also how to manually compute this information.

Shapes are GeoDataFrame object, a subclass of GeoDataFrame where the geometric information is specified in the geometry column. Since they are dataframes, they in particular contain the index, which can be accessed with

Circles require a column named radius and the rows in the columns geometry need to be of type shapely.Point. Polygons/multipolygons require the type of the rows in the column geometry to be shapely.Polygon/shapely.MultiPolygon. These are the only requirements, and the extra columns can be used for annotation.

Points are represented as “lazy” (using Dask) pandas dataframes. Similarly as above, they have an index. The spatial information is specified by the x and y columns (for 2D points) and the x, y, z columns (for 3D points). The rest of the columns can be used to store annotations. The blobs dataset already stores some annotations in those columns.

2D and 3D images have respectively dimensions ('c', 'y', 'x') and ('c', 'z', 'y', 'x'). Unlike for the SpatialElements above, images do not contain information on instances and in particular they do not have an index. Nevertheless, the coordinates of the dimension c of images can be specified, thus giving a name for each channel.

Channels can be accessed using the utils function get_channels(), which operates on both single-scale and multi-scale images.

The channels can also be accessed directly from the xarray.DataArray object. For instance for a single-scale image we have

To set the channels we recommend to use the parsers Image2DModel.parse() and Image3DModel.parse(). For instance

Tables can annotate any SpatialElement that have an index, so they can annotate labels, shapes and points. Tables can also be specified without defining the annotation target; images do not have an index so they cannot be annotated by a table, but one could use a table without an annotation target to effectively annotate the channels of the image. Tables cannot annotate tables.

An AnnData table offers a more powerful way to store annotations as opposed to the methods described before. The AnnData object can store sparse and dense matrices, multiple layers (=variants) of these matrices, and can store annotations for the rows and columns for these matrices in terms of tensors, dataframes and matrices of pairwise relationships. We refer to the anndata documentation (https://anndata.readthedocs.io/en/latest/) for a full description of this and here we limit to the following graphical schematic.

Each table contains some metadata that defines the annotation target (if any) of the table. This metadata is constituted by:

the region, region_key and instance_key triplet, stored in table.uns;

two columns of the DataFrame stored in table.obs.

A table that doesn’t annotate any element doesn’t contain any of the above metadata. Instead, in order to define the annotation targets of a table, the above metadata is defined as follows:

region is either a string either a list of strings, and describes the list of targets, i.e. the SpatialElements that the table annotates.

region_key is a string, and is the name of a column of the dataframe table.obs which describes, for each row, which is the SpatialElement that the rows refers to;

instance_key is a string, and is the name of a column of the dataframe table.obs which describes, for each row, which is the index of the particular annotated instance (which is inside the SpatialElement annotated by the row).

A few more details on the two dataframe columns.

The column named after region_key must have string either categorical type; it should nevertheless be categorical and the framework will warn the user to convert it as categorical before performing computationally expensive operations.

The column named after instance_key must be either have numerical either string type.

Finally, you may notice that the information contained in region is redunant (as it can be computed as the list of unique values of the column named after region_key) and it may even get out-of-sync (for instance after subsetting the rows). For these reasons, in a future release we will simplify the metadata by dropping region, deriving it automatically instead. Anyway, currently we are maintaining it for legacy reasons.

Warning! Please note that we haven’t mentioned the index of the table. In fact, we do not use the index of the table!

The above information is summarized in the following graphical slide.

We provide a function get_values() that can be useful to retrive one or more columns of annotations for an element, independently if the annotations is stored in a table or in the elment. Here is an example.

Here are some recommendation on when to store the annotations in the SpatialElement and when in the AnnData table:

we suggest to use the AnnData table when the annotations are complex, require the use of dense or sparse matrices and when there could be the need to reuse them between elements;

for small annotations, like storing the name or some comments for some regions of interest sometimes elements annotation are more handy;

when a point element is large (from 100 million rows), it may be worth, from a performance perspective, to store the annotation information directly in the point element instead that using an external AnnData table.

Let’s now see an example. Blobs contains one table. Let’s see what it is annotating by looking at the region, region_key and instance_key metadata, which can be accessed using the utils function get_region_key().

We can see that this information is present in sdata["table"].obs. Here region are the names of the SpatialElements being annotated, the region_key corresponds to the column in .obs containing per row which SpatialElement is annotated by that row and instance_key specifies the column with per row the information which index of the SpatialElement the table is annotating.

If we want to retrieve either of the three, there are three helper functions that allow for this, namely get_annotated_regions, get_region_key_column and get_instance_key_column. Either of these take only the AnnDatatable as an argument. Below we show an example:

We have a helper function, set_table_annotates_spatialelement to change the metadata regarding the annotation target of table in a SpatialData object. This function takes as arguments the table_name, region and optionally the region_key and instance_key. The latter two don’t have to necessarily be specified if the table is already annotating a SpatialElement. The current values will be reused if not specified. For any of the arguments specified, they must be present at their respective location in the SpatialDataobject or table.

Here we will create a new circles element, with a circle for each instance of the labels element, and we will make the table annotate this new element. Let’s plot the labels with their annotations, let’s set the table to annotate the new element and then let’s also plot it.

Tables in Spatialdata are AnnData tables. Creating a table that does not annotate a SpatialElement is as simple as constructing an Anndata table. In this case the table should not contain region, region_key and instance_key metadata. Here an example of a table storing a dummy codebook:

Now let us create a table that annotates multiple SpatialElements. Note that the order of the indices does not have to match the order of the indices in the SpatialElement. To showcase this we perform a permutation of the indices. Also, the dtypeof the index column of the SpatialElement must match the dtype of the instance_key column in the table. If this is not the case this will result in an error when trying to add the table to the SpatialData object. Lastly, not every index of the SpatialElement has to be present in the instance_key column of the SpatialData table and vice versa. We will later show functions to deal with these cases.

In order to retrieve matching and non-matching parts of a SpatialElement and the annotating tables we can perform SQL like join operations on the table. For this, we have the function join_spatialelement_table. It takes as arguments:

the SpatialData object

spatial_element_name as either a str or a list of str

the table name as a str

the parameter how which indicates what kind of SQL like operation to perform (left, left_exclusive, inner, right or right_exclusive).

the match_rows argument, that you can use to match either to the indices of the SpatialElement (left) or the instance_key column of the table (right). The default here is no, so no matching.

It is also possible to avoid passing the SpatialData object and directly pass a list of SpatialElements and a list of their names, please see the documentation for all the details.

Let us now showcase the function by first removing some indices from blobs_polygonsand then performing a join.

Above we see that the table only contains those annotations corresponding to shapes that are still in blobs_polygons. The element_dict only contains SpatialElements used in the join. Let us now repeat the join but with the table rows matching the indices of blobs_polygons.

Let us now add the filtered annotations back to the SpatialData object. Since the new table is a subset of the original one, the region value may now have gone out of sync. We provide a convenience function that recompute the correct value for region. When in a future release we remove the use of region this extra step will not be needed.

Lastly, we can also do the join operation on multiple SpatialElements at the same time.

So far we have shown that you can do join operations when the elements and the table are both in a SpatialData object. However, you can also perform this operation on SpatialElements / tables outside SpatialData objects:

For the joins on Shapes and Points elements any type of join is supported and also any kind of matching is supported. For Labels elements however, only the left join is supported and also only no and left are supported for the argument match_rows. This because for Labels the SQL like join behaviour would otherwise be complex to implement due to masking out of particular labels potentially being an expensive operation. We also did not forsee a usecase for this. In case you have a use case for this, please get in touch with us by either opening an issue on github or via our discourse.

We will now end the presentation on annotations with a high-level discussion of a use case that could be addressed with our framework.

Suppose to have a microscopy image showing cells and to derive two cell segmentation masks from it, using two different algorithms. The segmentation masks may be similar but not identical: some cells may greatly overlap but others may be present in one segmentation but not in the other. Also, you may be interested in storing some annotations for the cells of the two segmentation masks, such as gene expression and image features.

You may want to compare the two segmentation masks based on spatial overlap and match/subset the tables to the common instances. This use case can be addresed using the SOPA, a tool relying on the spatialdata infrastructure.

In particular, the use case described above require the following steps, available in spatialdata and/or in SOPA:

store the microscopy image and the two segmentation masks (labels objects)

store the gene expression and image feature information for each of the two segmentation masks

(implemented in SOPA) convert the segmentation masks to shapes element (GeoDataFrame objects of polygons/multipolygons)

change the annotation target of the tables from the labels to the newly created shapes elements

(implemented in SOPA) match the polygonal segmentation masks based on spatial overlap using the geopandas APIs

filter/match the tables with the new set of common cells using the spatialdata join operations

II. Use SpatialData with your data: SpatialElements and tables

Create SpatialData objects from scratch

**Examples:**

Example 1 (python):
```python
from spatialdata.datasets import blobs

sdata = blobs()
sdata
```

Example 2 (unknown):
```unknown
SpatialData object with:
├── Images
│     ├── 'blobs_image': SpatialImage[cyx] (3, 512, 512)
│     └── 'blobs_multiscale_image': MultiscaleSpatialImage[cyx] (3, 512, 512), (3, 256, 256), (3, 128, 128)
├── Labels
│     ├── 'blobs_labels': SpatialImage[yx] (512, 512)
│     └── 'blobs_multiscale_labels': MultiscaleSpatialImage[yx] (512, 512), (256, 256), (128, 128)
├── Points
│     └── 'blobs_points': DataFrame with shape: (<Delayed>, 4) (2D points)
├── Shapes
│     ├── 'blobs_circles': GeoDataFrame shape: (5, 2) (2D shapes)
│     ├── 'blobs_multipolygons': GeoDataFrame shape: (2, 1) (2D shapes)
│     └── 'blobs_polygons': GeoDataFrame shape: (5, 1) (2D shapes)
└── Tables
      └── 'table': AnnData (26, 3)
with coordinate systems:
▸ 'global', with elements:
        blobs_image (Images), blobs_multiscale_image (Images), blobs_labels (Labels), blobs_multiscale_labels (Labels), blobs_points (Points), blobs_circles (Shapes), blobs_multipolygons (Shapes), blobs_polygons (Shapes)
```

Example 3 (python):
```python
import numpy as np
from spatialdata import get_element_instances

print(get_element_instances(sdata["blobs_multiscale_labels"]))
print(np.unique(sdata["blobs_multiscale_labels"]["scale0"]["image"].data.compute()))
```

Example 4 (unknown):
```unknown
Index([ 0,  1,  2,  3,  4,  5,  6,  8,  9, 10, 11, 12, 13, 15, 16, 17, 18, 19,
       20, 22, 23, 24, 25, 26, 27, 29, 30],
      dtype='int16')
[ 0  1  2  3  4  5  6  8  9 10 11 12 13 15 16 17 18 19 20 22 23 24 25 26
 27 29 30]
```

---

## Interchangeability between raster and vector representations — spatialdata

**URL:** https://spatialdata.scverse.org/en/stable/tutorials/notebooks/notebooks/examples/labels_shapes_interchangeability.html

**Contents:**
- Interchangeability between raster and vector representations
- Contents
- Interchangeability between raster and vector representations#
- Labels vectorization#
- Rasterization#
  - Shapes rasterization#
  - Points rasterization#
- Rasterization of binned data#
  - Creating some example binned data#
  - Calling rasterize_bins()#

This tutorial, showcases the following:

Vectorization, i.e. the convertion of labels into shapes

Rasterization, i.e. the convertion of shapes (or points) into labels

Rasterization of binned data, i.e. a performant lazy conversion of shapes (or points) representing grid-like bins into multi-channel images

Each label value (i.e., an integer value > 0) will be converted into a shapely Polygon or MultiPolygon.

Let’s visualize the vectorized outline (black) on top of the raster labels (colored).

Sometimes an approximation of the polygons/multipolygons is enough for some certain use cases. Such conversion is available via the function to_circles().

Note how in this case the large multipolygon on the top of the figure (shown also below) is approximated by a circle whose centroid is outside the multipolygon, because of the fact that it has 2 distant components. Except for this, we can see that the circles approximation for the other shapes is good.

Rasterization consist in creating a 2D image representing geometries (polygons / multipolygons / points in this tutorial).

We want to transform the following polygons into images:

Here, by default, we “count” the shapes. I.e., it will produce an image of shape (1, y, x) with zeros where there is no shape, ones where there is one shape, two if two shapes overlap, and so on.

The argument target_unit_to_pixels is the ratio between the unit of the coordinate system and the resulting image size. Here, we set target_unit_to_pixels=0.1, which consequently divides by 10 the image size (and resolution):

Please note that in the above image the rasterized shapes show a pixel offset; this is a known bug that is tracked here: https://github.com/scverse/spatialdata/issues/165.

With the rasterization below, we don’t retain the ID of each shape. To have separated values for each shape, we can use instance_key_as_default_value_key=True. The first shape will be rasterized with ones, the second shape with 2, and so on.

Note that, in case two shapes overlap, only the first one is kept. If the shapes are highly overlapping, it is therefore recommended to use a different rasterization choice, shown later.

When shapes are highly overlapping, the previous rasterization will result in information lost. Therefore, we provide return_single_channel=False below to create an image of shape (c, y, x), where c is the number of different shapes to be rasterized. This way, we ensure no information is lost, and each channel will correspond to one shape.

Please consider that this increases the size of the returned object, it is therefore recommended to use this strategy when only a small number of shapes to rasterize is present (e.g. a few large anatomical annotations, as opposed to a large collection of cells). When instead large collection of shapes is to be rasterized, we recommend to call rasterize() multiple times, each time around a crop around the shape.

Points, for instance transcripts, can also be rasterized.

A simple case is to count the transcripts:

Each pixel intensity represents the number of transcripts at this specific location. Here, the image have a shape (1, y, x), i.e. all points are rasterized into one single channel.

It’s also possible to rasterize points that are grouped into different categories. For instance, below we rasterize transcripts for each gene. For that, we provided value_key="genes" to denote that the column "genes" from sdata["blobs_points"] contains the genes names. It will output an image of shape (c, y, x), where c is the number of different genes.

In addition to rasterize(), we developed a specialized function to cover the case in which grid-like bins data needs to be rasterized.

For example, as explained thoroughly in the Visium HD example notebook, Visium HD data is represented as a collection of ~10 million vector geometries, each annotated by a sparse gene expression vector of length 20000 (i.e. together, the gene expression is represented as a 10000000 x 20000 sparse matrix). Crucially, the Visium HD geometries are arranged in a regular grid, we call such data binned data.

For binned data, we could represent each bin as a single pixel, resulting in a compact, convenient representation. This is what the rasterize_bins() function enables.

The rasterize_bins() function also addresses the two following challenges:

in the Visium HD example above, the data is too big and the size of the rasterized output would be around ~180 GB! For this reason rasterize_bins() returns a lazy xarray.DataArray object that can be accessed channel-wise performantly (but please pay attention not to call .compute() on the whole object).

in the Visium HD dataset the grid onto which the bins are arranged is not axis-aligned with respect to the xy axes. The rasterize_bins() function takes into account for this by requiring to pass as argument both the coordinates of the centroids of the bins, and the row/column indices of the bins. Then it computes an affine transformation that aligns the rasterized bins with the original data.

Let’s see this with an example.

The plots above show that the rasterized data align with the original bins (squares).

Internally, the data is represented as a regular image.

The function rasterize_bins() inferred the required alignment that was used in the plot above. Here is how to access the coordinate transformation.

Finally, please notice that rasterize_bins() can also be used when the bins are represented as MultiPolyogons, Circles or Points.

Integrate/aggregate signals across spatial layers

**Examples:**

Example 1 (unknown):
```unknown
%load_ext jupyter_black
```

Example 2 (python):
```python
from spatialdata import rasterize, to_circles, to_polygons
from spatialdata.datasets import blobs
import spatialdata_plot  # noqa: F401
```

Example 3 (unknown):
```unknown
sdata = blobs()
sdata
```

Example 4 (unknown):
```unknown
SpatialData object
├── Images
│     ├── 'blobs_image': DataArray[cyx] (3, 512, 512)
│     └── 'blobs_multiscale_image': DataTree[cyx] (3, 512, 512), (3, 256, 256), (3, 128, 128)
├── Labels
│     ├── 'blobs_labels': DataArray[yx] (512, 512)
│     └── 'blobs_multiscale_labels': DataTree[yx] (512, 512), (256, 256), (128, 128)
├── Points
│     └── 'blobs_points': DataFrame with shape: (<Delayed>, 4) (2D points)
├── Shapes
│     ├── 'blobs_circles': GeoDataFrame shape: (5, 2) (2D shapes)
│     ├── 'blobs_multipolygons': GeoDataFrame shape: (2, 1) (2D shapes)
│     └── 'blobs_polygons': GeoDataFrame shape: (5, 1) (2D shapes)
└── Tables
      └── 'table': AnnData (26, 3)
with coordinate systems:
    ▸ 'global', with elements:
        blobs_image (Images), blobs_multiscale_image (Images), blobs_labels (Labels), blobs_multiscale_labels (Labels), blobs_points (Points), blobs_circles (Shapes), blobs_multipolygons (Shapes), blobs_polygons (Shapes)
```

---

## 

**URL:** https://spatialdata.scverse.org/en/stable/_sources/tutorials/notebooks/notebooks/examples/labels_shapes_interchangeability.ipynb

---

## Spatial omics datasets — spatialdata

**URL:** https://spatialdata.scverse.org/en/stable/tutorials/notebooks/datasets/README.html

**Contents:**
- Spatial omics datasets
- Contents
- Spatial omics datasets#
- Licenses abbreviations#
- Artificial datasets#
- References#

Here you can find all datasets necessary to run the example notebooks already converted to the ZARR file format.

If you want to convert additional datasets check out the scripts available in the spatialdata sandbox.

S3 URLs cannot be opened directly in a web browser. They should be treated as Zarr stores. For example, appending .zgroup to any of the URLs will allow you to see that file.

Filename (spatialdata-sandbox)

work with data remotely (see note below)

visium_associated_xenium_io

CyCIF (MCMICRO output)

Small lung adenocarcinoma [4]

Colorectal carcinoma [6]

Imaging Mass Cytometry (Steinbock output)

4 different cancers (SCCHN, BCC, NSCLC, CRC) [7][8][9]

Molecular Cartography (SPArrOW output)

Hepa and NIH3T3 cells [13]

For the first 3 datasets, we also provide a version of them in which they are all aligned in a common coordinate system, and where we added the cell-type information, as described in our paper, to annotate the Xenium cells.

Filename (spatialdata-sandbox)

work with data remotely (see note below)

visium_associated_xenium_io

CCA: Creative Common Attribution

CC0 1.0 DEED: CC0 1.0 Universal (CC0 1.0) Public Domain Dedication

CC BY 4.0 DEED: Creative Common Attribution 4.0 International

CC BY-NC 4.0 DEED: Creative Common Attribution-NonCommercial 4.0 International

The data retains the license of the original published data.

Also, here you can find additional datasets and resources for methods developers.

If you use the datasets please cite the original sources and double-check their license.

From https://www.10xgenomics.com/datasets/visium-hd-cytassist-gene-expression-libraries-of-mouse-intestine

Janesick, A. et al. High resolution mapping of the breast cancer tumor microenvironment using integrated single cell, spatial and in situ analysis of FFPE tissue. bioRxiv 2022.10.06.510405 (2022) doi:10.1101/2022.10.06.510405.

Schapiro, D. et al. MCMICRO: A scalable, modular image-processing pipeline for multiplexed tissue imaging. Cold Spring Harbor Laboratory 2021.03.15.435473 (2021) doi:10.1101/2021.03.15.435473.

Moffitt, J. R. et al. Molecular, spatial, and functional single-cell profiling of the hypothalamic preoptic region. Science 362, (2018).

Hartmann, F. J. et al. Single-cell metabolic profiling of human cytotoxic T cells. Nat. Biotechnol. (2020) doi:10.1038/s41587-020-0651-8.

Windhager, J., Bodenmiller, B. & Eling, N. An end-to-end workflow for multiplexed image processing and analysis. bioRxiv 2021.11.12.468357 (2021) doi:10.1101/2021.11.12.468357.

Eling, N. & Windhager, J. Example imaging mass cytometry raw data. (2022). doi:10.5281/zenodo.5949116.

Eling, N. & Windhager, J. steinbock results of IMC example data. (2022). doi:10.5281/zenodo.7412972.

Guilliams, Martin, et al. “Spatial proteogenomics reveals distinct and evolutionarily conserved hepatic macrophage niches.” Cell 185.2 (2022) doi:10.1016/j.cell2021.12.018

Pollaris, Lotte, et al. “SPArrOW: a flexible, interactive and scalable pipeline for spatial transcriptomics analysis.” bioRxiv (2024) doi:10.1101/2024.07.04.601829

See https://github.com/giovp/spatialdata-sandbox/blob/main/spacem_scseahorse1/README.md

See https://github.com/giovp/spatialdata-sandbox/blob/main/spacem_helanih3t3/README.md

Raster data and translations (technical topic)

---

## Technology focus: 10x Genomics Visium — spatialdata

**URL:** https://spatialdata.scverse.org/en/stable/tutorials/notebooks/notebooks/examples/technology_visium.html

**Contents:**
- Technology focus: 10x Genomics Visium
- Contents
- Technology focus: 10x Genomics Visium#
- Loading the data#
- Visualise the data#
  - Color the visium spots by gene expression#
  - For reproducibility#

This notebook will present a rough overview of the plotting functionalities that spatialdata implements for Visium data.

Please download the data from here: Visium dataset and rename it (eventually using symlinks) to visium_brain.zarr.

We’re going to create a naiive visualisation of the data, overlaying the Visium spots and the tissue images. For this, we need to load the spatialdata_plot library which extends the sd.SpatialData object with the .pl module.

We can see that the data contains two coordinate systems (ST8059050 and ST8059052) with image and spot information each. In SpatialData, these spots are represented as Shapes. When giving no further parameters, one panel is generated per coordinate system with the members that have been specified in the function call. We can see that the spots are aligned to the tissue representation which is also respected by the plotting logic.

However, the spots are all grey since we have not provided any information on what they should encode. Such information can be found in the Table attribute (which is an anndata.AnnData table) of the SpatialData object, either in the data itself or the obs attribute.

To use this information in our plot, we pass the name of the column by which we want to color our expression to color. Furthermore, we are going to subset the data to only one coordinate system.

We can also provide ax objects to spatialdata_plot for further customisation.

Deep learning example on image tiles

Technology focus: MIBI-TOF

**Examples:**

Example 1 (unknown):
```unknown
visium_zarr_path = "./visium_brain.zarr"
```

Example 2 (unknown):
```unknown
import spatialdata as sd
import spatialdata_plot  # noqa: F401

visium_sdata = sd.read_zarr(visium_zarr_path)
visium_sdata
```

Example 3 (unknown):
```unknown
SpatialData object, with associated Zarr store: /ictstr01/home/icb/tim.treis/projects/spatialdata-notebooks/notebooks/examples/visium_brain.zarr
├── Images
│     ├── 'ST8059048_hires_image': DataArray[cyx] (3, 2000, 1969)
│     ├── 'ST8059048_lowres_image': DataArray[cyx] (3, 600, 591)
│     ├── 'ST8059050_hires_image': DataArray[cyx] (3, 2000, 1968)
│     ├── 'ST8059050_image': DataArray[cyx] (3, 2000, 1968)
│     ├── 'ST8059050_lowres_image': DataArray[cyx] (3, 600, 590)
│     └── 'ST8059052_image': DataArray[cyx] (3, 2000, 1950)
├── Shapes
│     ├── 'ST8059048': GeoDataFrame shape: (2987, 2) (2D shapes)
│     ├── 'ST8059050': GeoDataFrame shape: (3497, 2) (2D shapes)
│     ├── 'ST8059050_shapes': GeoDataFrame shape: (3497, 2) (2D shapes)
│     └── 'ST8059052_shapes': GeoDataFrame shape: (2576, 2) (2D shapes)
└── Tables
      └── 'table': AnnData (6484, 31053)
with coordinate systems:
    ▸ 'ST8059048', with elements:
        ST8059048_hires_image (Images), ST8059048 (Shapes)
    ▸ 'ST8059050', with elements:
        ST8059050_hires_image (Images), ST8059050_image (Images), ST8059050 (Shapes), ST8059050_shapes (Shapes)
    ▸ 'ST8059052', with elements:
        ST8059052_image (Images), ST8059052_shapes (Shapes)
with the following elements in the Zarr store but not in the SpatialData object:
    ▸ table (Table)
```

Example 4 (unknown):
```unknown
visium_sdata.pl.render_images().pl.render_shapes().pl.show("ST8059050")
```

---

## Technology focus: CosMx — spatialdata

**URL:** https://spatialdata.scverse.org/en/stable/tutorials/notebooks/notebooks/examples/technology_cosmx.html

**Contents:**
- Technology focus: CosMx
- Contents
- Technology focus: CosMx#
- Loading the data#
- Visualise the data#

This notebook will present a rough overview of the plotting functionalities that spatialdata implements for COSMX data.

Please download the data from here: CosMx dataset and adjust the variable containing the location of the .zarr file.

As we can see, the data contains 30 slides which would make plotting very cumbersome. Thereofore, we will only focus on one coordinate systems for now (2) but then also later provide a plot of all coordinate systems. Let’s visualise some of the data contained in the spatialdata object. For this, we will need to load the spatialdata-plot library.

We can see that the points layer features too many points to properly visualise in a small’ish plot. Therefore, we reduce their number to only 1 % of the total.

Furthermore, we are going to convert the CellComp column of the points layer to a categorical column. This will allow us to colour the points by their cell type.

We can further overlay that information with the cell_labels. This will allow us to see which points actually lay inside the borders of an annotated cell.

We can see, that the 0 label locates outside of the annotated cells. Finally, let’s visualise all images contained in the data.

Technology focus: MERFISH

Technology focus: Visium HD

**Examples:**

Example 1 (unknown):
```unknown
cosmx_zarr_path = "./cosmx.zarr"
```

Example 2 (unknown):
```unknown
import warnings

import spatialdata as sd
import spatialdata_plot  # noqa: F401

warnings.filterwarnings("ignore")

cosmx_sdata = sd.read_zarr(cosmx_zarr_path)
cosmx_sdata
```

Example 3 (unknown):
```unknown
SpatialData object, with associated Zarr store: /Users/macbook/embl/projects/basel/spatialdata-sandbox/cosmx_io/data.zarr
├── Images
│     ├── '1_image': DataArray[cyx] (3, 3648, 5472)
│     ├── '2_image': DataArray[cyx] (3, 3648, 5472)
│     ├── '3_image': DataArray[cyx] (3, 3648, 5472)
│     ├── '4_image': DataArray[cyx] (3, 3648, 5472)
│     ├── '5_image': DataArray[cyx] (3, 3648, 5472)
│     ├── '6_image': DataArray[cyx] (3, 3648, 5472)
│     ├── '7_image': DataArray[cyx] (3, 3648, 5472)
│     ├── '8_image': DataArray[cyx] (3, 3648, 5472)
│     ├── '9_image': DataArray[cyx] (3, 3648, 5472)
│     ├── '10_image': DataArray[cyx] (3, 3648, 5472)
│     ├── '11_image': DataArray[cyx] (3, 3648, 5472)
│     ├── '12_image': DataArray[cyx] (3, 3648, 5472)
│     ├── '13_image': DataArray[cyx] (3, 3648, 5472)
│     ├── '14_image': DataArray[cyx] (3, 3648, 5472)
│     ├── '15_image': DataArray[cyx] (3, 3648, 5472)
│     ├── '16_image': DataArray[cyx] (3, 3648, 5472)
│     ├── '17_image': DataArray[cyx] (3, 3648, 5472)
│     ├── '18_image': DataArray[cyx] (3, 3648, 5472)
│     ├── '19_image': DataArray[cyx] (3, 3648, 5472)
│     ├── '20_image': DataArray[cyx] (3, 3648, 5472)
│     ├── '21_image': DataArray[cyx] (3, 3648, 5472)
│     ├── '22_image': DataArray[cyx] (3, 3648, 5472)
│     ├── '23_image': DataArray[cyx] (3, 3648, 5472)
│     ├── '24_image': DataArray[cyx] (3, 3648, 5472)
│     ├── '25_image': DataArray[cyx] (3, 3648, 5472)
│     ├── '26_image': DataArray[cyx] (3, 3648, 5472)
│     ├── '27_image': DataArray[cyx] (3, 3648, 5472)
│     ├── '28_image': DataArray[cyx] (3, 3648, 5472)
│     ├── '29_image': DataArray[cyx] (3, 3648, 5472)
│     └── '30_image': DataArray[cyx] (3, 3648, 5472)
├── Labels
│     ├── '1_labels': DataArray[yx] (3648, 5472)
│     ├── '2_labels': DataArray[yx] (3648, 5472)
│     ├── '3_labels': DataArray[yx] (3648, 5472)
│     ├── '4_labels': DataArray[yx] (3648, 5472)
│     ├── '5_labels': DataArray[yx] (3648, 5472)
│     ├── '6_labels': DataArray[yx] (3648, 5472)
│     ├── '7_labels': DataArray[yx] (3648, 5472)
│     ├── '8_labels': DataArray[yx] (3648, 5472)
│     ├── '9_labels': DataArray[yx] (3648, 5472)
│     ├── '10_labels': DataArray[yx] (3648, 5472)
│     ├── '11_labels': DataArray[yx] (3648, 5472)
│     ├── '12_labels': DataArray[yx] (3648, 5472)
│     ├── '13_labels': DataArray[yx] (3648, 5472)
│     ├── '14_labels': DataArray[yx] (3648, 5472)
│     ├── '15_labels': DataArray[yx] (3648, 5472)
│     ├── '16_labels': DataArray[yx] (3648, 5472)
│     ├── '17_labels': DataArray[yx] (3648, 5472)
│     ├── '18_labels': DataArray[yx] (3648, 5472)
│     ├── '19_labels': DataArray[yx] (3648, 5472)
│     ├── '20_labels': DataArray[yx] (3648, 5472)
│     ├── '21_labels': DataArray[yx] (3648, 5472)
│     ├── '22_labels': DataArray[yx] (3648, 5472)
│     ├── '23_labels': DataArray[yx] (3648, 5472)
│     ├── '24_labels': DataArray[yx] (3648, 5472)
│     ├── '25_labels': DataArray[yx] (3648, 5472)
│     ├── '26_labels': DataArray[yx] (3648, 5472)
│     ├── '27_labels': DataArray[yx] (3648, 5472)
│     ├── '28_labels': DataArray[yx] (3648, 5472)
│     ├── '29_labels': DataArray[yx] (3648, 5472)
│     └── '30_labels': DataArray[yx] (3648, 5472)
├── Points
│     ├── '1_points': DataFrame with shape: (<Delayed>, 9) (2D points)
│     ├── '2_points': DataFrame with shape: (<Delayed>, 9) (2D points)
│     ├── '3_points': DataFrame with shape: (<Delayed>, 9) (2D points)
│     ├── '4_points': DataFrame with shape: (<Delayed>, 9) (2D points)
│     ├── '5_points': DataFrame with shape: (<Delayed>, 9) (2D points)
│     ├── '7_points': DataFrame with shape: (<Delayed>, 9) (2D points)
│     ├── '8_points': DataFrame with shape: (<Delayed>, 9) (2D points)
│     ├── '9_points': DataFrame with shape: (<Delayed>, 9) (2D points)
│     ├── '10_points': DataFrame with shape: (<Delayed>, 9) (2D points)
│     ├── '11_points': DataFrame with shape: (<Delayed>, 9) (2D points)
│     ├── '12_points': DataFrame with shape: (<Delayed>, 9) (2D points)
│     ├── '13_points': DataFrame with shape: (<Delayed>, 9) (2D points)
│     ├── '14_points': DataFrame with shape: (<Delayed>, 9) (2D points)
│     ├── '15_points': DataFrame with shape: (<Delayed>, 9) (2D points)
│     ├── '16_points': DataFrame with shape: (<Delayed>, 9) (2D points)
│     ├── '17_points': DataFrame with shape: (<Delayed>, 9) (2D points)
│     ├── '18_points': DataFrame with shape: (<Delayed>, 9) (2D points)
│     ├── '19_points': DataFrame with shape: (<Delayed>, 9) (2D points)
│     ├── '20_points': DataFrame with shape: (<Delayed>, 9) (2D points)
│     ├── '21_points': DataFrame with shape: (<Delayed>, 9) (2D points)
│     ├── '22_points': DataFrame with shape: (<Delayed>, 9) (2D points)
│     ├── '23_points': DataFrame with shape: (<Delayed>, 9) (2D points)
│     ├── '24_points': DataFrame with shape: (<Delayed>, 9) (2D points)
│     ├── '25_points': DataFrame with shape: (<Delayed>, 9) (2D points)
│     ├── '26_points': DataFrame with shape: (<Delayed>, 9) (2D points)
│     ├── '27_points': DataFrame with shape: (<Delayed>, 9) (2D points)
│     ├── '28_points': DataFrame with shape: (<Delayed>, 9) (2D points)
│     ├── '29_points': DataFrame with shape: (<Delayed>, 9) (2D points)
│     └── '30_points': DataFrame with shape: (<Delayed>, 9) (2D points)
└── Tables
      └── 'table': AnnData (106660, 980)
with coordinate systems:
    ▸ '1', with elements:
        1_image (Images), 1_labels (Labels), 1_points (Points)
    ▸ '2', with elements:
        2_image (Images), 2_labels (Labels), 2_points (Points)
    ▸ '3', with elements:
        3_image (Images), 3_labels (Labels), 3_points (Points)
    ▸ '4', with elements:
        4_image (Images), 4_labels (Labels), 4_points (Points)
    ▸ '5', with elements:
        5_image (Images), 5_labels (Labels), 5_points (Points)
    ▸ '6', with elements:
        6_image (Images), 6_labels (Labels)
    ▸ '7', with elements:
        7_image (Images), 7_labels (Labels), 7_points (Points)
    ▸ '8', with elements:
        8_image (Images), 8_labels (Labels), 8_points (Points)
    ▸ '9', with elements:
        9_image (Images), 9_labels (Labels), 9_points (Points)
    ▸ '10', with elements:
        10_image (Images), 10_labels (Labels), 10_points (Points)
    ▸ '11', with elements:
        11_image (Images), 11_labels (Labels), 11_points (Points)
    ▸ '12', with elements:
        12_image (Images), 12_labels (Labels), 12_points (Points)
    ▸ '13', with elements:
        13_image (Images), 13_labels (Labels), 13_points (Points)
    ▸ '14', with elements:
        14_image (Images), 14_labels (Labels), 14_points (Points)
    ▸ '15', with elements:
        15_image (Images), 15_labels (Labels), 15_points (Points)
    ▸ '16', with elements:
        16_image (Images), 16_labels (Labels), 16_points (Points)
    ▸ '17', with elements:
        17_image (Images), 17_labels (Labels), 17_points (Points)
    ▸ '18', with elements:
        18_image (Images), 18_labels (Labels), 18_points (Points)
    ▸ '19', with elements:
        19_image (Images), 19_labels (Labels), 19_points (Points)
    ▸ '20', with elements:
        20_image (Images), 20_labels (Labels), 20_points (Points)
    ▸ '21', with elements:
        21_image (Images), 21_labels (Labels), 21_points (Points)
    ▸ '22', with elements:
        22_image (Images), 22_labels (Labels), 22_points (Points)
    ▸ '23', with elements:
        23_image (Images), 23_labels (Labels), 23_points (Points)
    ▸ '24', with elements:
        24_image (Images), 24_labels (Labels), 24_points (Points)
    ▸ '25', with elements:
        25_image (Images), 25_labels (Labels), 25_points (Points)
    ▸ '26', with elements:
        26_image (Images), 26_labels (Labels), 26_points (Points)
    ▸ '27', with elements:
        27_image (Images), 27_labels (Labels), 27_points (Points)
    ▸ '28', with elements:
        28_image (Images), 28_labels (Labels), 28_points (Points)
    ▸ '29', with elements:
        29_image (Images), 29_labels (Labels), 29_points (Points)
    ▸ '30', with elements:
        30_image (Images), 30_labels (Labels), 30_points (Points)
    ▸ 'global', with elements:
        1_image (Images), 2_image (Images), 3_image (Images), 4_image (Images), 5_image (Images), 6_image (Images), 7_image (Images), 8_image (Images), 9_image (Images), 10_image (Images), 11_image (Images), 12_image (Images), 13_image (Images), 14_image (Images), 15_image (Images), 16_image (Images), 17_image (Images), 18_image (Images), 19_image (Images), 20_image (Images), 21_image (Images), 22_image (Images), 23_image (Images), 24_image (Images), 25_image (Images), 26_image (Images), 27_image (Images), 28_image (Images), 29_image (Images), 30_image (Images), 1_labels (Labels), 2_labels (Labels), 3_labels (Labels), 4_labels (Labels), 5_labels (Labels), 6_labels (Labels), 7_labels (Labels), 8_labels (Labels), 9_labels (Labels), 10_labels (Labels), 11_labels (Labels), 12_labels (Labels), 13_labels (Labels), 14_labels (Labels), 15_labels (Labels), 16_labels (Labels), 17_labels (Labels), 18_labels (Labels), 19_labels (Labels), 20_labels (Labels), 21_labels (Labels), 22_labels (Labels), 23_labels (Labels), 24_labels (Labels), 25_labels (Labels), 26_labels (Labels), 27_labels (Labels), 28_labels (Labels), 29_labels (Labels), 30_labels (Labels), 1_points (Points), 2_points (Points), 3_points (Points), 4_points (Points), 5_points (Points), 7_points (Points), 8_points (Points), 9_points (Points), 10_points (Points), 11_points (Points), 12_points (Points), 13_points (Points), 14_points (Points), 15_points (Points), 16_points (Points), 17_points (Points), 18_points (Points), 19_points (Points), 20_points (Points), 21_points (Points), 22_points (Points), 23_points (Points), 24_points (Points), 25_points (Points), 26_points (Points), 27_points (Points), 28_points (Points), 29_points (Points), 30_points (Points)
    ▸ 'global_only_image', with elements:
        1_image (Images), 2_image (Images), 3_image (Images), 4_image (Images), 5_image (Images), 6_image (Images), 7_image (Images), 8_image (Images), 9_image (Images), 10_image (Images), 11_image (Images), 12_image (Images), 13_image (Images), 14_image (Images), 15_image (Images), 16_image (Images), 17_image (Images), 18_image (Images), 19_image (Images), 20_image (Images), 21_image (Images), 22_image (Images), 23_image (Images), 24_image (Images), 25_image (Images), 26_image (Images), 27_image (Images), 28_image (Images), 29_image (Images), 30_image (Images)
    ▸ 'global_only_labels', with elements:
        1_labels (Labels), 2_labels (Labels), 3_labels (Labels), 4_labels (Labels), 5_labels (Labels), 6_labels (Labels), 7_labels (Labels), 8_labels (Labels), 9_labels (Labels), 10_labels (Labels), 11_labels (Labels), 12_labels (Labels), 13_labels (Labels), 14_labels (Labels), 15_labels (Labels), 16_labels (Labels), 17_labels (Labels), 18_labels (Labels), 19_labels (Labels), 20_labels (Labels), 21_labels (Labels), 22_labels (Labels), 23_labels (Labels), 24_labels (Labels), 25_labels (Labels), 26_labels (Labels), 27_labels (Labels), 28_labels (Labels), 29_labels (Labels), 30_labels (Labels), 1_points (Points), 2_points (Points), 3_points (Points), 4_points (Points), 5_points (Points), 7_points (Points), 8_points (Points), 9_points (Points), 10_points (Points), 11_points (Points), 12_points (Points), 13_points (Points), 14_points (Points), 15_points (Points), 16_points (Points), 17_points (Points), 18_points (Points), 19_points (Points), 20_points (Points), 21_points (Points), 22_points (Points), 23_points (Points), 24_points (Points), 25_points (Points), 26_points (Points), 27_points (Points), 28_points (Points), 29_points (Points), 30_points (Points)
```

Example 4 (unknown):
```unknown
cosmx_sdata.pl.render_images().pl.show(coordinate_systems=["2"])
```

---

## 

**URL:** https://spatialdata.scverse.org/en/stable/_sources/tutorials/notebooks/notebooks/examples/sdata_from_scratch.ipynb

---

## Annotating regions of interest with napari — spatialdata

**URL:** https://spatialdata.scverse.org/en/stable/tutorials/notebooks/notebooks/examples/napari_rois.html

**Contents:**
- Annotating regions of interest with napari
- Contents
- Annotating regions of interest with napari#
- Adding shapes annotations#
- Manipulating the shapes in napari#
- Lasso annotations#
- Extracting cells under the regions#
- Limitations#

how to use napari for drawing regions of interesets and how to access these annotations via code.

assuming these saved regions are anatomical regions of interterest, how to extract the Visium spots/cells under these regions.

You can download the processed Visium data (already aligned) from here: Visium dataset. In alternative you can obtain the data by running this analysis notebook.

Please rename the file to visium_aligned.zarr and place it in the same folder as this notebook (or use symlinks to make the data accessible).

We can use napari to draw rectangles and generic polygons.

This is the procedure to annotate and save the shapes (shown in the GIF):

open napari with Interactive() from napari_spatialdata

create a new Shapes layer in napari

(optional) rename the layer

(optional) change the fill and border propoerties for easier visualization

select the “Rectangle tool” or the “Polygon tool”

(optional) use the napari functions to move/delete/modify the shapes (shown later)

save the annotation to the SpatialData object by pressing Shift + E (if you called Interactive() passing multiple SpatialData objects, the annotations will be saved to one of them).

When pressing Shift + E, the shapes are saved. Anyway, for making this notebook reproducible, let’s manually hardcode the shapes that have been drawn in the GIF above. The code produces data that is equivalent to the one given by napari. Note that we could have also put the shapes in a new SpatialData objects, saved this to Zarr and loaded it here.

Importantly, notice how the shapes "my_shapes", now available in the SpatialData object, are aligned to the "aligned" coordinate system. This is because the shapes have been drawn when the coordinate system "aligned" was selected in napari.

The shapes are stored in a geopandas.GeoDataFrame as shapely.Polygon objects. Hence we can use them in any geopandas/shapely workflow.

We can quickly see the shapes in the notebook (thanks to shapely). For more complex visualization involving different elements or different coordinate system we can rely on spatialdata-plot.

Here is an example of how we can use napari to move/modify/delete some of the shapes, and save them to another layer (in-place overwrite is also supported).

Interactive(visium_sdata)

We saved the new layer as my_shapes_2 inside the same SpatialData object (again using the "aligned" coordinate system).

As above, let’s hardcode the shapes to make this notebook reproducible.

We are working with the napari developers for enabling a lasso tool for drawing anatomical annotations. This functionality will be part of napari as a new button in the user interface. With SpatialData it will be possible to save and represent the annotatoins in-memory, as shown above. The lasso tool will have support for both mouse/trackpad and graphic tables.

In the GIF you can see a preview, the experimental code is available at https://github.com/napari/napari/pull/5555.

Let’s now find the cells under each of the three regions of interest and record, in the table as a categorical column, which category each cell belongs. We will use the spatial query API polygon_query(); a separate tutorial is available for it and we will further assume the reader being familiar which such functionality.

Let’s find, for each saved shape, the table of cells it contains.

Note that polygon_query only returns a table in case of the table annotating an element in the resulting queried SpatialData object. Other tables are filtered out. Should you want to keep tables that are not annotating any elements in the resulting SpatialData object, a parameter filter_tables set to False can be passed on to the polygon_query function. Which region(s) or elements a table annotates can be retrieved as follows:

It can be that a table is annotating an element but is still not returned after the polygon query. The reason in that case is that the resulting table didn’t contain any rows annotating elements in the result of the query.

Now, let’s add a categorical column to the original full table, named 'annotation', with default categorical value 'unassigned'. Then, let’s assign, for each row in the 3 subtables, its value to the name of the relative region of interest.

Let’s visualize the result.

Currently we support saving rectangles, polygons and points with napari (see the landmark tutorial). We currently don’t support saving circles, ellipses or segments as well as overwriting existing elements. The latter will be possible very soon though. Furthermore, we ignore the style parameters that napari provides, such us fill color, border color, points size and line width. If you are interested in saving these types of annotations please get in touch with us or join the NGFF discussions on annotations in GitHub.

Spatial query/subsampling

Use landmark annotations to align multiple -omics layers

**Examples:**

Example 1 (unknown):
```unknown
# %load_ext jupyter_black
```

Example 2 (python):
```python
import numpy as np
import pandas as pd
import spatialdata as sd
from geopandas import GeoDataFrame
from shapely import Polygon
from spatialdata.models import ShapesModel
from spatialdata.transformations import Identity

import spatialdata_plot  # noqa: F401

# from napari_spatialdata import Interactive
```

Example 3 (unknown):
```unknown
visium_sdata = sd.read_zarr("visium_aligned.zarr")
```

Example 4 (python):
```python
shape0 = np.array([[7758.0, 11577.0, 11577.0, 7758.0, 7758.0], [10928.0, 10928.0, 17197.0, 17197.0, 10928.0]])

shape1 = np.array([[11721.0, 14712.0, 14712.0, 11721.0, 11721.0], [12117.0, 12117.0, 16801.0, 16801.0, 12117.0]])
# fmt: off
shape2 = np.array(
    [
        [
            31320.0,28114.0,26745.0,26060.0,22998.0,23863.0,23899.0,29159.0,29195.0,32113.0,31789.0,33230.0,31320.0,
        ],
        [
            23286.0,20764.0,20836.0,19215.0,18170.0,15756.0,12081.0,12766.0,14567.0,17125.0,18530.0,20692.0,23286.0,
        ],
    ]
)
# fmt: on


def numpy_to_shapely(x: np.array) -> Polygon:
    return Polygon(list(map(tuple, x.T)))


gdf = GeoDataFrame({"geometry": [numpy_to_shapely(shape0), numpy_to_shapely(shape1), numpy_to_shapely(shape2)]})
gdf = ShapesModel.parse(gdf, transformations={"aligned": Identity()})
visium_sdata.shapes["my_shapes"] = gdf
```

---

## 

**URL:** https://spatialdata.scverse.org/en/stable/_sources/tutorials/notebooks/notebooks/examples/densenet.ipynb

---

## 

**URL:** https://spatialdata.scverse.org/en/stable/_sources/tutorials/notebooks/notebooks/examples/tables.ipynb

---

## 

**URL:** https://spatialdata.scverse.org/en/stable/_sources/tutorials/notebooks/notebooks/examples/alignment_using_landmarks.ipynb

---

## 

**URL:** https://spatialdata.scverse.org/en/stable/_sources/tutorials/notebooks/notebooks/examples/intro.ipynb

---

## 

**URL:** https://spatialdata.scverse.org/en/stable/_sources/tutorials/notebooks/notebooks/examples/technology_cosmx.ipynb

---

## Integrate/aggregate signals across spatial layers — spatialdata

**URL:** https://spatialdata.scverse.org/en/stable/tutorials/notebooks/notebooks/examples/aggregation.html

**Contents:**
- Integrate/aggregate signals across spatial layers
- Contents
- Integrate/aggregate signals across spatial layers#
- Aggregating images by labels (segmentation mask for nuclei)#
- Aggregating points (transcripts) by shapes (nuclei boundaries)#
- Aggregating shapes by shapes (coarsing the nuclei into a grid)#
  - Creating the checkboard grid#
  - Creating the hexagonal grid#
  - Creating the circles object#
  - Aggregate the nuclei into the grids#

In this notebook, we will describe some usage principles for the aggregate method.

Please download the data from here: mouse_liver dataset and adjust the variable containing the location of the .zarr file.

We can do various type of aggregations:

aggregate images by labels

aggregate points by shapes

aggregate shapes by shapes

Aggregations between mixed raster and non-raster types can be performed after manually calling spatialdata.vectorize() or spatialdata.rasterize().

The API function for aggregation is spatialdata.aggregate. It is also possible to perform aggregation using the convenience method spatialdata.SpatialData.aggregate, which simply calls the previous one and automatically fills some values (values_sdata and by_sdata) with self; we will see this below.

As default, the aggregation function is sum but it can be changed with the agg_func parameter. We can inspect the table inside the returned SpatialData object to confirm that the operation results in retrieving the mean intensity of each image channel within the boundaries of the labels. We can also visualize the results with spatialdata-plot. By overlaying the labels with the channel where we performed aggregation, we can better appreciate the results. Labels that overlap with high intensity of the channels have indeed a higher mean intensity.

The features of the new table are the following:

We can also aggregate points by shapes. For example, let’s count the number of points that overlap each shape.

Here we see the points and shapes that we will use for aggregation.

1153548 rows × 3 columns

The value_key parameters specifies which columns of the points dataframe will be aggregated.

Let’s color by the var value Adgre1 of the aggregate table (that is, we color by the numbers of points of type Adgre1 inside each shape).

The colormap represents the number of counts for the selected variable (gene Adgre1).

Let’s create two grids, a checkboard grid and an hexagonal grid. Let’s coarse the nuclei into these two grids. The target element for the aggregation doesn’t need to be a grid, it could be composed for instance of handdrawn regions of interest.

Here are some simple functions to create some grids, represented as GeoDataFrame objects. The grid will span the extend of the data.

Note, here we only have the global coordinate system, and all the coordinate transformations are Identity(), so in the following we can omit specifying the coordinate system and coordinate transformation informations to get_extent() and ShapesModel.parse().

Here are some extra details on the usage of aggregate().

The aggregate() API can be used to aggregate variables (var) from X of the table, but also from the obs columns and from columns of GeoDataFrame/DaskDataFrame objects. Here are some examples.

This is the case that we saw above, but let’s see it recapped here.

The table annotates the nucleus boundaries, as we can see from this:

3375 rows × 3 columns

Let’s add a new column to the GeoDataFrame.

3375 rows × 2 columns

Above we used the aggregate() method of SpatialData. The function version is equivalent, with the difference that the method conveniently fills in eventually missing values of values_sdata and by_sdata with self.

So these two calls are equivalent:

One can also directly pass to values or by a SpatialElement. So also this is an equivalent call, except for the fact that now the string hexagonal_grid is never passed to aggregate(), so a default name for the name of the resulting SpatialElement will be used.

To conclude, the notebook covers the main anspect of the aggregation operation. Please refer to the API documentation for a complete technical description of all the parameters.

Create SpatialData objects from scratch

Interchangeability between raster and vector representations

**Examples:**

Example 1 (unknown):
```unknown
%load_ext autoreload
%autoreload 2

%load_ext jupyter_black
```

Example 2 (unknown):
```unknown
import spatialdata
import spatialdata_plot  # noqa: F401
```

Example 3 (unknown):
```unknown
sdata = spatialdata.read_zarr("./mouse_liver.zarr")

print(sdata)
```

Example 4 (unknown):
```unknown
SpatialData object, with associated Zarr store: /Users/macbook/embl/projects/basel/spatialdata-sandbox/mouse_liver/data.zarr
├── Images
│     └── 'raw_image': DataTree[cyx] (1, 6432, 6432), (1, 1608, 1608)
├── Labels
│     └── 'segmentation_mask': DataArray[yx] (6432, 6432)
├── Points
│     └── 'transcripts': DataFrame with shape: (<Delayed>, 3) (2D points)
├── Shapes
│     └── 'nucleus_boundaries': GeoDataFrame shape: (3375, 1) (2D shapes)
└── Tables
      └── 'table': AnnData (3375, 99)
with coordinate systems:
    ▸ 'global', with elements:
        raw_image (Images), segmentation_mask (Labels), transcripts (Points), nucleus_boundaries (Shapes)
```

---

## 

**URL:** https://spatialdata.scverse.org/en/stable/_sources/tutorials/notebooks/notebooks/examples/transformations.ipynb

---

## 

**URL:** https://spatialdata.scverse.org/en/stable/_sources/tutorials/notebooks/notebooks/examples/technology_mibitof.ipynb

---

## II. Use SpatialData with your data: SpatialElements and tables — spatialdata

**URL:** https://spatialdata.scverse.org/en/stable/tutorials/notebooks/notebooks/examples/models2.html

**Contents:**
- II. Use SpatialData with your data: SpatialElements and tables
- Contents
- II. Use SpatialData with your data: SpatialElements and tables#
- Data models: validation and parsing#
- Images#
  - Lazy loading of images#
- Labels#
- Points#
- Shapes#
  - Circles#

In the previous notebook we saw how to load and save SpatialData objects from Zarr, how to construct them from scratch (assuming that the SpatialElement and tables are available) and maniupulate them.

We will show how to create the SpatialElement and tables from scratch. We will see this for images, labels, points, shapes (circles, polygons/multipolygons) and tables.

This notebook is technically detailed; if you first prefer a more practical introduction we suggest to skip the text and just read the commented code. Also, if you need some code to get started you can look at the source code for the readers implemented in spatialdata-io.

In order to represent SpatialElements and annotation tables, we decided not to introduce new Python classes. Instead, we opted for representing the data using existing classes that are already widely developed and used. Still, we sometimes needed extra structure for those objects.

To accomplish this, for each type of element (e.g. images) that we support, we provide two functions: a validation function and a parser.

The validation function determines if the element adheres to the extra structure that we need. Practically, when a SpatialData object is constructed, or when a SpatialElement or a annotation table is added to an existing SpatialData object, the object will be validated. If the validation is not met, the user will receive an error message with instructions on how to fix this.

The parser function takes input data in various formats, converts them to the standard representation for the element and returns an object that is always guaranteed to be valid.

Before diving into the details, let’s show a simple example of how to parse and validate a 2D image.

Before delving into the details of each specific element type, let’s first see some common characteristic of data models.

The correct syntax for single-dispatch. Most of the parsers and some of the validators are implemented using the single-dispatch Python construct, to automatically calls an appropriate secondary function based on the type of the first argument. As such, the first argument must be unnamed. In other words, calling Image2DModel.parse(data=image) is incorrect, while Image2DModel.parse(image) is the correct syntax.

Passing coordinate transformations. All the parsers, except for the one for tables, accept the argument transformations, to specify a dict of coordinate transformations for the element.

We support 2D and 3D images. The axes (in this order) for 2D images are ('c', 'y', 'x'). The axes for 3D images are ('c', 'z', 'y', 'x'). We support both single-scale images (aka regular images) and multi-scale images (i.e. the same image downscaled multiple times).

We use the classes xarray.DataArray and datatree.DataTree respectively for single-scale and multi-scale images.

the datatree.DataTree class is currently being moved to the xarray package, in the future it will be accessible as xarray.DataTree, thus without the need of the datatree package.

Since the above objects are xarray objects, they inherit the benefits of xarray. In particular:

they contain coordinates;

they can represent the data in chunks;

they support storing lazy-loaded data with Dask.

Currently, the xarray coordinates are not transformed by coordinate transformations. This is being tracked here https://github.com/scverse/spatialdata/issues/308 and will be addressed in a future release.

The examples below cover the main use cases; please refer to the documentation for all the details.

As we quickly saw before, the parser accepts different data types. Currently supported types are numpy.arrays, xarray.DataArray and dask.array.core.Array.

The parser returns a DataArray/DataTree object that internally relies on a lazy representation using Dask. You can use this to construct lazy-loaded and lazy-computable objects. You can also use chunked data + lazy computations to specify and then run distributed computations on the object.

To load the data in memory, you can use .compute().

The data types for labels are identical as the ones used for images. Most of the considerations and code examples above are valid, with the following distincions:

labels don’t have the c channel

therefore their valid axes are ('y', 'x') for 2D labels and ('z', 'y', 'x') for 3D labels;

therefore they don’t accept the c_coords kwargs argument in the parser.

the dtype for labels needs to be an integer.

Points are represented as a dataframe object of type dask.dataframe.core.DataFrame, which is the Dask version (=”lazy”) of a regular pandas.DataFrame.

Points can be 2D or 3D, and this is determined by the availability, respectively, of the x, y or of the x, y, z columns. These coordinates columns must be of numerical type.

Points can have any additional other column, for instance storing a gene id information for each point location.

The single-dispatch mechanism for .parse() allows to construct points from numpy arrays, from pandas dataframes and from Dask dataframes. Let’s see examples for this and also how to specify additional columns beyond x, y, z.

We represent collections vector geometry objects, which we denote with shapes, using the GeoDataFrame class from geopandas.

The geopandas library builds on established geospatial infrastructure such as GDAL and GEOS and defines a convenient extension to pandas.DataFrame objects which account for spatial information.

In a nutshell, a GeoDataFrame object is a pandas.DataFrame object which contains an additional column specifying, for each row, a geometry object. The geometry object is specified using shapely classes.

In spatialdata, a shape model is a GeoDataFrame object with a column called geometry specifying the geometry information.

We support the representation of colletions of polygons/multipolygons and collections of circles. Currently mixing these two categories in a single object is not supported.

we represent polygon/multipolygons with a GeoDataFrame object for which the geometry column contains shapely.Polygon and/or shapely.MultiPolygon objects;

we represent circles with a GeoDataFrame object for which the geometry column contains shapely.Point objects; the dataframe must have an additional column called radius.

There is also a second way to construct a shapes object, from the ragged array representation of the geopandas object that we use internally. This is technical and described in the documentation but we do not recommened its use, so we will omit it here.

We can visualize the shapes object with the spatialdata-plot library.

Shapes objects can also be parsed directly from a GeoJSON file. Let’s show this.

The final type of elements that we support are annotations tables via AnnData objects. Tables are extensively descirbed in our other notebook tutorial “Working with annotations in SpatialData”, so here we add some code examples.

We conclude with a more technical discussion. We are in the process of incorporating user feedback and simplify the user experience around our data model. We expect therefore these technical considerations to become relaxed over time. And of course, any feedback is welcome.

Here is a set of convenience functions and suggestions to easily identify which is the type of an element.

We define the type alias SpatialElement as a union type

therefore any element (=spatial element + table) is of type SpatialElement | AnnData.

The above is not enough, it does not distinguish between labels and images, nor between 2D images and 3D images. Also it doesn’t allow to distinguish between circles and polygons/multipolygons. To solved this, we can look at the model. Here below is the code.

Currently images, labels and points are represented as lazy object, and if you want to see their values, or if you want to execute a lazy computation on them, .compute() needs to be called. On the other hand tables and shapes are fully load into memory. We want to add the flexibility for the user to choose between lazy and non-lazy representation for each element and easily swtich between them. This is being tracked here: https://github.com/scverse/spatialdata/issues/293.

The library geopandas has limited support for z coordinates in the sense that they can be stored but every operation is “planar” and it ignores the z dimension. This is one of the reason why currently we are separating between points (stored as Dask dataframes) and shapes (stored as geopandas dataframes).

Anyway, we could still use geopandas for 3D data and manually implement missing 3D cases. In fact, after receiving user feedback we are considering performing the following simplification to the models.

Drop the separation between points and circles: circles could be just points with a radius.

Use the library dask-geopandas to allow lazy representation for shapes (this is required for points since points datasets are usually much bigger).

Practically, until this is finalized, the user can still convert between Dask dataframe points elements and GeoDataFrame representations of them (which do not pass ShapesModel.validation(), using the helper functions shown next.

This conversion can be useful if the user is interested in using the geopandas APIs directly.

Finally, note that shapes should always be 2D. It is possible to construct 3D shapes but the validation will warn you and suggest to remove the third dimension. Let’s see this.

The validation gave warnings and you can see that the output shows POINT Z, POLYGON Z and MULTIPOLYGON Z. Let’s see how to drop the z dimension.

More Advanced topic. Let’s now examine the relationship between the DataArray object and the DataTree object.

I. Use SpatialData with your data: the SpatialData object.

Working with annotations in SpatialData

**Examples:**

Example 1 (python):
```python
from scipy.datasets import face

# raw data
image = face()
print(type(image))
image.shape
```

Example 2 (unknown):
```unknown
<class 'numpy.ndarray'>
```

Example 3 (unknown):
```unknown
(768, 1024, 3)
```

Example 4 (python):
```python
import pytest
from spatialdata.models import Image2DModel

# numpy arrays do not pass validation
with pytest.raises(ValueError, match="Unsupported data type: <class 'numpy.ndarray'>."):
    Image2DModel().validate(image)

# let's parse the data
parsed_image = Image2DModel.parse(image, dims=("y", "x", "c"))

# now passes validation (=can be placed inside a SpatialData object)
Image2DModel().validate(parsed_image)

# parsed_image is a regular xarray.DataArray object (discussed later), and as such it can be used outside
# the SpatialData library (e.g. with the libraries dask-image, xarray-spatial, ...)
parsed_image
```

---

## Technology focus: MERFISH — spatialdata

**URL:** https://spatialdata.scverse.org/en/stable/tutorials/notebooks/notebooks/examples/technology_merfish.html

**Contents:**
- Technology focus: MERFISH
- Contents
- Technology focus: MERFISH#
- Loading the data#
- Visualise the data#

This notebook will present a rough overview of the plotting functionalities that spatialdata implements for MERFISH data.

Please download the data from here: MERFISH dataset and adjust the variable containing the location of the .zarr file.

We’re going to create a naiive visualisation of the data, overlaying the annotated anatomical regions contained in anatomical and the tissue image. For this, we need to load the spatialdata_plot library which extends the sd.SpatialData object with the .pl module. Furthermore, we will only select the elements we want to plot using pp.get_elements().

The MERFISH data also contains points which we have so far not visualised. This can be done with the pl.render_points() function. However, since we have over 3 million points, we will only render 1 % of them as to not overplot the image.

Furthermore, we can overlay all 3 layers and color the points by an annotation.

Technology focus: MIBI-TOF

Technology focus: CosMx

**Examples:**

Example 1 (unknown):
```unknown
merfish_zarr_path = "./merfish.zarr"
```

Example 2 (unknown):
```unknown
import spatialdata as sd
import spatialdata_plot  # noqa: F401

merfish_sdata = sd.read_zarr(merfish_zarr_path)
merfish_sdata
```

Example 3 (unknown):
```unknown
SpatialData object, with associated Zarr store: /Users/macbook/embl/projects/basel/spatialdata-sandbox/merfish/data.zarr
├── Images
│     └── 'rasterized': DataArray[cyx] (1, 522, 575)
├── Points
│     └── 'single_molecule': DataFrame with shape: (<Delayed>, 3) (2D points)
├── Shapes
│     ├── 'anatomical': GeoDataFrame shape: (6, 1) (2D shapes)
│     └── 'cells': GeoDataFrame shape: (2389, 2) (2D shapes)
└── Tables
      └── 'table': AnnData (2389, 268)
with coordinate systems:
    ▸ 'global', with elements:
        rasterized (Images), single_molecule (Points), anatomical (Shapes), cells (Shapes)
```

Example 4 (unknown):
```unknown
merfish_sdata.subset(["anatomical", "rasterized"]).pl.render_images().pl.render_shapes(
    fill_alpha=0.5, outline=True
).pl.show()
```

---

## 

**URL:** https://spatialdata.scverse.org/en/stable/_sources/tutorials/notebooks/notebooks/examples/spatial_query.ipynb

---

## 

**URL:** https://spatialdata.scverse.org/en/stable/_sources/tutorials/notebooks/notebooks/examples/technology_xenium.ipynb

---

## Raster data and translations (technical topic) — spatialdata

**URL:** https://spatialdata.scverse.org/en/stable/tutorials/notebooks/notebooks/examples/transformations_advanced.html

**Contents:**
- Raster data and translations (technical topic)
- Contents
- Raster data and translations (technical topic)#
- Workarounds#
- A simpler approach that we will implement#
- Other technical topics#
- Transformations and Axes#
- Transformations between coordinate systems#

The following is a technical topic, and may not be relevant for all users.

Due to some differences between the on-disk model (NGFF specification) and the in-memory model (Xarray), our current implementation is that if you call transform() on a raster object (image, labels), the translation part of the transformation will not be applied. Similarly, if you perform a query operation to the data, the returned raster data will contain a translation object to correct for the (0, 0) pixel.

This can create confusion because if you have an image and some points aligned to them, it may look like that after calling transform() the pixels of the image and the coordiantes of the points do not correspond anymore. But this is expected by design: the elements are not guaranteed to be aligned coordinate-wise, what is aligned is the data after applying a transformation to a common coordinate system, and since the image will still contain a translation, the alignment is preserved.

We anticipate that we are implementing a cleaner approach in this repository https://github.com/BioImageTools/ngff-transformations: the plan is to move out the transformation code from the spatialdata framework so that it’s accessible also for the bioimaging community, not only to users working with spatial omics data.

Let’s discuss the currently implemented approach via code in the examples below.

Please download the data from here: mouse_liver dataset and adjust the variable containing the location of the .zarr file.

For simplicity, we will transform the multiscale raw image (DataTree) as a “flat” DataArray:

Let’s translate the image and the nucleus boundaries. As you can see, spatialdata-plot shows the data correctly (notice how the x and y ranges change in the subplot on the right).

Now let’s transform the data, as you would expect, we obtain the same plot.

But notice how the image still contains a translation, while the nucleus_boundaries now don’t.

This can create confusion. Let’s manually plot the data to show the source of confusion.

Below you will see that the data seems to be not aligned, but this is expected; as we saw above, when transformations are considered (e.g. when making the plot with spatialdata-plot) the data is correcly shown as aligned.

Being aware of the implemented behavior is generally enough to avoid bugs like the one that appears in the plot above.

Still, we have 2 functions that can be useful: the rasterize() function and then transform_to_data_extent().

The first function, rasterize(), lets you rasterize the data into a target bounding box specified in a desired coordinate system. Translation/rotations/etc will be applied and 0 (black) will be used to pad all the portions of the image outside its extent. This function can be helpful because it “pads” the translation part with 0.

The second function, transform_to_data_extent(), first computes the extent of the data using spatialdata.get_extent() and then transforms all the elements (images, shapes, etc) to the data extent such that all the elemnts will have the same transformation. In this way the correspondance between pixels and coordinates is guaranteed.

Crucially, now all the elements have the same transformation (up to half pixel difference, due to the bug referenced in the previous notebook)!

This means that now we can manually slice both the raster and vector data, since they are aligned together also in the intrinsic (“pixel”) coordinate system.

Let’s show a preview of what we are implementing next. Here we are slicing the vector and raster data using the xarray and geopandas APIs (no coordinate systems are used, we operate on the coordinates).

The simplicity of the operation above comes with several limitations, in particular:

no affine transformations are supported

no support for multiple coordinate systems

the transformations are not serialized in a interoperable format like NGFF.

We designed and are gradually implementing a new system that will bridge the NGFF transformations and the coordinate-based xarray approach to transformations. This will enable to interchengeably write code that operates on the NGFF transformations and on the xarray coordinates (as shown in the code snipepd above). This will greatly simplify the challenges discussed previously, without sacrificing the power of NGFF transformations. See the status of our implementation here: https://github.com/scverse/spatialdata/issues/308 and here https://github.com/BioImageTools/ngff-transformations.

Let’s conclude the tutorial with some important, but more technical, topics.

As quickly shown above, given a transformation object, we can compute an affine matrix from it with the spatialdata.transformations.Transformation.to_affine_matrix() method. This method takes as input the axes of the input element and the axes of the output element. The affine matrix is built consistently according to the input and output axes.

Let’s see an example. Consider this Translation object.

We can choose the affine matrix representation that we need, by specifying input and output axes.

The affine matrix is built consistently according to the input and output axes; the axes at input and output can also have mismatch and the affine matrix will be built accordingly.

This is what interally allows to specify the same transformations to different types of elements (for instance xyz points and cyx images) and still get consistent results.

notice that z doesn’t appear in the output axes since it was not in the input axes, but c is passed through since it was in the input axes This is the same matrix that gets printed as output above.

As we mentioned before, SpatialData doesn’t allow to store transformations between coordinate systems, or between elements, only between elements and coordinate systems. Still, SpatialData also allows to compute the transformation between any pair of {element, coordinate system). This is possible with using the spatialdata.ops.get_transformation_between_coordinate_systems() function, which internally computes the graph of transformations and finds a path among transformations and their inverses (when they exist).

The function takes as argument the SpatialData object and the names of the coordinate systems. It returns the transformation that needs to be applied to the elements in the first coordinate system to be converted to the second coordinate system.

Let’s see an example.

In the example above, we are effectively only returning the transformation that is needed to map the elements to the global coordinate system, and vice versa. Notice how one transformation is the inverse of the other.

To complete the example, let’s use the function to derive a transformation between different coordinate systems (above we used it to derive the transformation between a coordinate system and an element). We first need to create a new coordinate system for some of the elements. We will just assign an spatialdata.transformations.Identity transfomation.

We then get the transformation between the "global" coordinate system and the "my_other_space0" coordinate system.

As expected, it is a spatialdata.transformations.Sequence transformation with an spatialdata.transformations.Affine and an spatialdata.transformations.Identity composed.

Implicit performance improvements when plotting raster data

Spatial omics datasets

**Examples:**

Example 1 (python):
```python
import matplotlib.pyplot as plt
import spatialdata
import spatialdata_plot  # noqa: F401
from spatialdata.transformations import (
    Affine,
    Identity,
    Translation,
    get_transformation,
    get_transformation_between_coordinate_systems,
    set_transformation,
)
```

Example 2 (unknown):
```unknown
sdata = spatialdata.read_zarr("./mouse_liver.zarr")
```

Example 3 (unknown):
```unknown
sdata["raw_image"] = sdata["raw_image"]["scale0"]["image"]
```

Example 4 (unknown):
```unknown
translation = Translation([2000.0, -2000], axes=("x", "y"))

set_transformation(sdata["raw_image"], translation)
set_transformation(sdata["nucleus_boundaries"], translation)

sdata.pl.render_images("raw_image").pl.render_shapes("nucleus_boundaries").pl.show(coordinate_systems=["global"])
```

---

## 

**URL:** https://spatialdata.scverse.org/en/stable/_sources/tutorials/notebooks/notebooks/examples/technology_merfish.ipynb

---

## Spatial query/subsampling — spatialdata

**URL:** https://spatialdata.scverse.org/en/stable/tutorials/notebooks/notebooks/examples/spatial_query.html

**Contents:**
- Spatial query/subsampling
- Contents
- Spatial query/subsampling#
- Overview#
- Load the data#
- Plotting the data#
- Filtering by coordinate system#
- Spatial query#
  - Bounding box query#
  - Transformations are preserved after spatial query#

Given a single-modal or multi-modal dataset, spatial queries allow to retrieve all the spatial elements and instances that are within a given rectangular window or polygonal shape. The returned object is a valid SpatialData object.

In this tutorial, we will learn how to filter SpatialData datasets by coordinate system and spatial queries. This is useful for selecting regions of interest for more in-depth processing and for generating visualizations. We will use a Visium dataset as an example in which we first select data by coordinate system and then by a bounding box.

First, we will load the Visium dataset. You can download the data here. Please name it visium_brain.zarr (eventually using symlinks). After loading the dataset, inspect the resulting spatialdata.SpatialData object. We see there are data from two Visium slides (i.e., two image and shapes pairs). The Images are the H&E images and the Shapes are the Visium spots. The sequence data from the spots are stored in the Table.

We can plot data and see that the visium spots from both datasets. We see that the two datasets are in separate coordinate systems.

For the remainder of this exercise, we will focus on the data from the library ST8059050. We can extract all of the data in our spatialdata.SpatialData dataset related to spatialdata.SpatialData by filtering by coordinate system. You can do so by calling the spatialdata.SpatialData.filter_by_coordinate_system() method on the spatialdata.SpatialData object and providing the desired coordinate system (ST8059050 in this case). When we plot the filtered dataset (sdata_ST8059050) we now see it only contains the data corresponding to library ST8059050.

We can also subset our SpatialData objects by spatial regions via the spatial query interface. For example, we can select the data contained within the rectangular bounding box show below in black.

We can subset the SpatialData object via the bounding_box query (spatialdata.SpatialData.query()). We must provide the minimum and maximum coordinates of the bounding box as well as the target coordintate system the bounding box coordinates correspond to. We see the resulting cropped_sdata object still contains the Image, Shapes, and Table elements, but they are all smaller. We can confirm this by plotting the resuling visium spots colored by their Sox2 expression below.

Importantly, transformations are preserved in the spatial query result such that the resulting data are still positioned correctly within their target coordinate system. Notice below that the cropped_sdata image now has an translation that accounts for the fact that the image has been cropped. Additionally, when we plot the cropped_sdata overlaid on the original sdata_ST8059050, we see that it remains positioned correctly.

We will query the data contained within a defined polygon. Note that here we hardcode the polygon to make the notebook reproducible, but in practice you can conveniently draw the polygon using napari (and then save it back to the object). This is shown in this other tutorial about annotations.

Transformations and coordinate systems

Annotating regions of interest with napari

**Examples:**

Example 1 (python):
```python
%load_ext jupyter_black

import matplotlib.patches as patches
import spatialdata as sd
from matplotlib import pyplot as plt
import spatialdata_plot  # noqa: F401

# from napari_spatialdata import Interactive
plt.style.use("dark_background")
```

Example 2 (unknown):
```unknown
sdata = sd.read_zarr("visium_brain.zarr")
print(sdata)
```

Example 3 (unknown):
```unknown
SpatialData object with:
├── Images
│     ├── 'ST8059048_hires_image': SpatialImage[cyx] (3, 2000, 1969)
│     ├── 'ST8059048_lowres_image': SpatialImage[cyx] (3, 600, 591)
│     ├── 'ST8059050_hires_image': SpatialImage[cyx] (3, 2000, 1968)
│     └── 'ST8059050_lowres_image': SpatialImage[cyx] (3, 600, 590)
├── Shapes
│     ├── 'ST8059048': GeoDataFrame shape: (4992, 2) (2D shapes)
│     └── 'ST8059050': GeoDataFrame shape: (3497, 2) (2D shapes)
└── Tables
      └── 'table': AnnData (8489, 31053)
with coordinate systems:
▸ 'ST8059048', with elements:
        ST8059048_hires_image (Images), ST8059048 (Shapes)
▸ 'ST8059050', with elements:
        ST8059050_hires_image (Images), ST8059050 (Shapes)
```

Example 4 (unknown):
```unknown
sdata.pl.render_shapes().pl.show()
```

---

## Deep learning example on image tiles — spatialdata

**URL:** https://spatialdata.scverse.org/en/stable/tutorials/notebooks/notebooks/examples/densenet.html

**Contents:**
- Deep learning example on image tiles
- Contents
- Deep learning example on image tiles#
- Preparing the data#
  - Getting the Zarr files#
- Visualizing the tiles#

We will show, as an example, how to train a Dense Net which predicts cell types Xenium data from an associated H&E image.

In particular this example shows that:

We can easily access and combine images and annotations across different technologies. For the sake of the example here we use the H&E image from Visium data, and the cell type information from overlapping Xenium data. Remarkably, the two modalities are spatially aligned via an affine transformation.

We generate image tiles with full control of the spatial extent and the pixel resolution.

We interface with popular frameworks for deep learning: Monai and PyTorch Lightning.

You can download the processed Visium and Xenium data (already aligned and Xenium with already the celltype information) from here: Visium dataset, Xenium dataset. In alternative you can obtain the data by running this analysis notebook.

Please rename the files to visium_aligned.zarr and xenium_aligned.zarr and place them in the same folder as this notebook (or use symlinks to make the data accessible).

Let’s create a new SpatialData object with just the elements we are interest in. We will predict the Xenium cell types from the Visium image, so let’s grab the cell circles and the table from the Xenium data, and the full resolution H&E image from Visium.

For the sake of reducing the computational requirements to run this example, let’s spatially subset the data.

Here is a visualization of the image and cell type data. Notice how the Visium image is rotated with respect to the Xenium data.

Let’s compute the mean Xenium cell diamater, we will use this to choose an appropriate image tile size.

Let’s find the list of all the cell types we are dealing with.

We now effortlessly define a PyTorch Dataset for the SpatialData object using the class ImageTileDataset().

In particular we want the following.

We want the tile size to be 32 x 32 pixels.

At the same time, we want each tile to have a spatial extent of 3 times the average Xenium cell diameter

For each tile we want to extract the value of the celltype_major categorical column and encode this into a one-hot vector. We will use the torchvision transforms paradigma for achieving this.

Technical note. There are some limitations when using PyTorch inside a Jupyter Notebook. Here we would need a function, that we call my_transform(), that we would use to apply a data transformation to the dataset. The function can’t be defined here in the notebook so we will import it from a separate Python file. For more details please see here: https://stackoverflow.com/a/65001152.

Here is the function that we would like to define.

Let’s now define a PyTorch Lightning data module to reduce the amount of boilerplate code we need to write.

Let’s define the Dense Net, that we import from Monai.

We are ready to train the model!

Here are the precitions from the model (napari screenshot).

Technology focus: 10x Genomics Visium

**Examples:**

Example 1 (unknown):
```unknown
%load_ext autoreload
%autoreload 2
%load_ext jupyter_black
```

Example 2 (python):
```python
import os
from typing import Dict

import numpy as np
import pandas as pd
import pytorch_lightning as pl
import torch
import torch.multiprocessing as mp
from monai.networks.nets import DenseNet121
from pytorch_lightning import LightningDataModule
from pytorch_lightning.callbacks import LearningRateMonitor
from pytorch_lightning.callbacks.progress import TQDMProgressBar
from pytorch_lightning.loggers import CSVLogger
from spatialdata import SpatialData, read_zarr, transform
from spatialdata.dataloader.datasets import ImageTilesDataset
from spatialdata.transformations import get_transformation
from torch.nn import CrossEntropyLoss
from torch.optim import Adam
from torch.utils.data import DataLoader
import spatialdata_plot  # noqa: F401

mp.set_start_method("spawn", force=True)
```

Example 3 (unknown):
```unknown
XENIUM_SDATA_PATH = "xenium_aligned.zarr"
VISIUM_SDATA_PATH = "visium_aligned.zarr"

assert os.path.isdir(XENIUM_SDATA_PATH)
assert os.path.isdir(VISIUM_SDATA_PATH)

xenium_sdata = read_zarr(XENIUM_SDATA_PATH)
visium_sdata = read_zarr(VISIUM_SDATA_PATH)

assert "celltype_major" in xenium_sdata["table"].obs, (
    "The Xenium data does not contain the cell types annotation; it seems that it refers to the Xenium "
    "Zarr data that has not been processed with the analysis notebook mentioned in the 'Getting the Zarr"
    "files' section."
)
```

Example 4 (unknown):
```unknown
merged = SpatialData(
    images={
        "CytAssist_FFPE_Human_Breast_Cancer_full_image": visium_sdata.images[
            "CytAssist_FFPE_Human_Breast_Cancer_full_image"
        ],
    },
    shapes={
        "cell_circles": xenium_sdata.shapes["cell_circles"],
        "cell_boundaries": xenium_sdata.shapes["cell_boundaries"],
    },
    tables={"table": xenium_sdata["table"]},
)
```

---

## Create SpatialData objects from scratch — spatialdata

**URL:** https://spatialdata.scverse.org/en/stable/tutorials/notebooks/notebooks/examples/sdata_from_scratch.html

**Contents:**
- Create SpatialData objects from scratch
- Contents
- Create SpatialData objects from scratch#
- 1) Extract the image from the Squidpy.ImageContainer#
- 2) Extract the spot centers from the AnnData object#
  - Calculate the spot radius#
- 3) Prepare and connect the AnnData to the rest of the data#
  - Connect the AnnData to the Shapes object#
- 4) Create and visualise the SpatialData object#
  - For reproducibility#

There might be situations in which one would like to benefit from the SpatialData ecosystem without necessarily coming from a place where the readers from spatialdata-io can be used to create the SpatialData objects. This notebook will show how to create SpatialData objects from scratch.

For this example, we’ll create a SpatialData object from the objects that are being provided through Squidpy.datasets.visium_hne_image() and Squidpy.datasets.visium_hne_adata(). To do so, we’ll follow these steps:

Extract the image from the Squidpy.ImageContainer and use the class SpatialData.Image2DModel prepare the image to be used by SpatialData.

Extract the spot centers from the AnnData object and use the class SpatialData.ShapesModel to prepare the tabular information to be used by SpatialData.

Prepare and connect the AnnData to the rest of the data.

Create and visualise the SpatialData object to verify that it worked

image: y (11757), x (11291), z (1), channels (3)

We can see that this function has downloaded the data and converted it into a Squidpy.ImageContainer object, which is a wrapper around a xarray.Dataset.

The actual image is stored in the image attribute of the Squidpy.ImageContainer object. We can extract it as a numpy array and create a SpatialData.Image2DModel object from it.

In the old Squidpy interface, all spatial information was stored in the AnnData slots. We’ll extract the spot centers from there. For Visium, it is sufficient to store the center of the spot circle and its radius.

In this dataset we do not have information on the size of the spot radii, but we can compute it. Let’s do this. 10x Genomics states

… each spot is 55 µm in diameter with a 100 µm center to center distance between spots.

We can use this information to calculate the approximate real radius of the spots in pixel.

2688 rows × 4 columns

Knowing that for a given row, consecutive spots are 100µm apart, let’s compute the pixels to µm conversion factor.

The plot below shows that for a fixed array_row, consecutive array_col values are incremented by 2.

Now that we know spot centers and the radius, let’s contruct the Shapes element for the SpatialData object. To do so we will call the parser from ShapesModel.

2688 rows × 2 columns

2688 rows × 2 columns

2688 rows × 2 columns

We see that the spot_id column matches the index of the Shapes object. This way, we can color the individual circles f.e. by expression values stored in the AnnData object.

Working with annotations in SpatialData

Integrate/aggregate signals across spatial layers

**Examples:**

Example 1 (python):
```python
import geopandas as gpd
import matplotlib.pyplot as plt
import pandas as pd
import spatialdata as sd
import spatialdata_plot as sdp  # noqa: F401
import squidpy as sq
from shapely.geometry import Point
from spatialdata.models import Image2DModel, ShapesModel, TableModel

sq_img = sq.datasets.visium_hne_image()
sq_img
```

Example 2 (unknown):
```unknown
sq_img.data
```

Example 3 (unknown):
```unknown
<xarray.Dataset> Size: 398MB
Dimensions:  (z: 1, y: 11757, x: 11291, channels: 3)
Coordinates:
  * z        (z) <U20 80B 'V1_Adult_Mouse_Brain'
Dimensions without coordinates: y, x, channels
Data variables:
    image    (y, x, z, channels) uint8 398MB dask.array<chunksize=(11757, 11291, 1, 3), meta=np.ndarray>
Attributes:
    coords:       CropCoords(x0=0, y0=0, x1=0, y1=0)
    padding:      CropPadding(x_pre=0, x_post=0, y_pre=0, y_post=0)
    scale:        1.0
    mask_circle:  False
```

Example 4 (unknown):
```unknown
array(['V1_Adult_Mouse_Brain'], dtype='<U20')
```

---

## 

**URL:** https://spatialdata.scverse.org/en/stable/_sources/tutorials/notebooks/notebooks/examples/aggregation.ipynb

---

## 

**URL:** https://spatialdata.scverse.org/en/stable/_sources/tutorials/notebooks/notebooks.md

---
