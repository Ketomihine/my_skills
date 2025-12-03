# Spatialdata-Docs-Local - Api

**Pages:** 41

---

## Technology focus: MIBI-TOF — spatialdata

**URL:** http://127.0.0.1:9179/en_latest_tutorials_notebooks_notebooks_examples_technology_mibitof.html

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
mibitof_zarr_path = "./mibitof.zarr"
```

Example 4 (python):
```python
import spatialdata as sd
import spatialdata_plot  # noqa: F401

mibitof_sdata = sd.read_zarr(mibitof_zarr_path)
mibitof_sdata
```

Example 5 (unknown):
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

Example 6 (unknown):
```unknown
spatialdata_plot
```

Example 7 (unknown):
```unknown
sd.SpatialData
```

Example 8 (unknown):
```unknown
mibitof_sdata.pl.render_images().pl.render_labels().pl.show()
```

Example 9 (python):
```python
import matplotlib.pyplot as plt

fig, axs = plt.subplots(ncols=3, nrows=1, figsize=(10, 4))

mibitof_sdata_subset = mibitof_sdata.filter_by_coordinate_system("point8")

mibitof_sdata_subset.pl.render_images().pl.show(ax=axs[0], title="image")

mibitof_sdata_subset.pl.render_labels().pl.show(ax=axs[1], title="labels")

mibitof_sdata_subset.pl.render_images().pl.render_labels().pl.show(ax=axs[2], title="both")

plt.tight_layout()
```

Example 10 (unknown):
```unknown
anndata.AnnData
```

Example 11 (unknown):
```unknown
SpatialData
```

Example 12 (unknown):
```unknown
mibitof_sdata["table"].to_df().head(3)
```

Example 13 (unknown):
```unknown
mibitof_sdata["table"].obs.head(3)
```

Example 14 (unknown):
```unknown
render_labels()
```

Example 15 (unknown):
```unknown
spatialdata-plot
```

Example 16 (unknown):
```unknown
mibitof_sdata.filter_by_coordinate_system("point16").pl.render_images().pl.render_labels(color="Cluster").pl.show()
```

Example 17 (unknown):
```unknown
mibitof_sdata.filter_by_coordinate_system("point16").pl.render_images().pl.render_labels(color="ASCT2").pl.show()
```

---

## SpatialData object — spatialdata

**URL:** http://127.0.0.1:9179/en_latest_api_SpatialData.html

**Contents:**
- SpatialData object
- Contents
- SpatialData object#

The SpatialData object.

The SpatialData object is a modular container for arbitrary combinations of SpatialElements and annotation tables. The elements can be accesses separately and are stored as standard types (anndata.AnnData, geopandas.GeoDataFrame, xarray.DataArray).

The elements need to pass a validation step. To construct valid elements you can use the parsers that we provide:

images (dict[str, DataArray | DataTree] | None (default: None)) – Dict of 2D and 3D image elements. The following parsers are available: Image2DModel, Image3DModel.

labels (dict[str, DataArray | DataTree] | None (default: None)) – Dict of 2D and 3D labels elements. Labels are regions, they can’t contain annotation, but they can be annotated by a table. The following parsers are available: Labels2DModel, Labels3DModel.

points (dict[str, DataFrame] | None (default: None)) – Dict of points elements. Points can contain annotations. The following parsers is available: PointsModel.

shapes (dict[str, GeoDataFrame] | None (default: None)) – Dict of 2D shapes elements (circles, polygons, multipolygons). Shapes are regions, they can’t contain annotation, but they can be annotated by a table. The following parsers are available: ShapesModel.

table – AnnData table containing annotations for regions (labels and shapes). The following parsers is available: TableModel.

The SpatialElements are stored with standard types:

images and labels are stored as xarray.DataArray or datatree.DataTree objects.

points are stored as dask.dataframe.DataFrame objects.

shapes are stored as geopandas.GeoDataFrame.

The table can annotate regions (shapesor labels) and can be used to store additional information. Points are not regions but 0-dimensional locations. They can’t be annotated by a table, but they can store annotation directly.

Create a SpatialData object from a dict of named elements and an optional table.

elements (dict[str, DataArray | DataTree | GeoDataFrame | DataFrame | AnnData]) – A dict of named elements, e.g. SpatialElements like images and labels and AnnData tables.

attrs (Mapping[Any, Any] | None (default: None)) – Additional attributes to store in the SpatialData object.

: The SpatialData object.

: The SpatialData object.

Get the regions annotated by a table.

table (AnnData) – The AnnData table for which to retrieve annotated regions.

: The annotated regions.

: The annotated regions.

Return the instance key column in table.obs containing for each row the instance id of that row.

table (AnnData) – The AnnData table.

: The instance key column.

: The instance key column.

KeyError – If the instance key column is not found in table.obs.

Get the column of table.obs containing per row the region annotated by that row.

table (AnnData) – The AnnData table.

: The region key column.

: The region key column.

KeyError – If the region key column is not found in table.obs.

Read a SpatialData object from a Zarr storage (on-disk or remote).

file_path (Path | str) – The path or URL to the Zarr storage.

selection (tuple[str] | None (default: None)) – The elements to read (images, labels, points, shapes, table). If None, all elements are read.

reconsolidate_metadata (bool (default: False)) – If the consolidated metadata store got corrupted this can lead to errors when trying to read the data.

: The SpatialData object.

: The SpatialData object.

Update the annotation target of the table using the region_key column in table.obs.

The table must already contain annotation metadata, e.g. the region, region_key and instance_key must already be specified for the table. If this is not the case please use TableModel.parse instead and specify the annotation metadata by passing the correct arguments to that function.

table (AnnData) – The AnnData table for which to set the annotation target.

region_key (str | None (default: None)) – The column in table.obs containing the rows specifying the SpatialElements being annotated. If None the current value for region_key in the annotation metadata of the table is used. If specified but different from the current region_key, the current region_key is overwritten.

: The table for which the annotation target has been set.

: The table for which the annotation target has been set.

Aggregate values by given region.

This function calls spatialdata.aggregate() with the convenience that values and by can be string without having to specify the values_sdata and by_sdata, which in that case will be replaced by self.

Please see spatialdata.aggregate() for the complete docstring.

Delete an element, or list of elements, from the Zarr store associated with the SpatialData object.

The element must be available in-memory and will not be removed from the SpatialData object in-memory storage.

element_name (str | list[str]) – The name(s) of the element(s) to delete.

If you pass a list of names, the elements will be deleted one by one. If an error occurs during the deletion of an element, the deletion of the remaining elements will not be attempted.

Important note on overwriting elements saved on disk. In general, it is not recommended to delete an element from the Zarr store with the intention of saving an updated version of the element that is available only in-memory. This is because data loss may occur if the execution is interrupted during writing.

Here are some recommendations:

the above scenario may be acceptable when the element to save can be easily recreated from the data;

if data recreation is not possible or computationally expensive, it is recommended to first save the element to a different location and then eventually copy it to the original desired location. Please note that this approach is not guaranteed to be always safe (e.g. if multiple processes are trying to write to the same Zarr store simultaneously, then the backup data may become corrupted).

Ultimately, it is the responsibility of the user to consider the implications of the current computational environment (e.g. operating system, local vs network storage, file permissions, …) and call this function appropriately (or implement a tailored solution), to prevent data loss.

Describe if elements are self-contained as a dict of element_name to bool.

: A dictionary of element_name to boolean values indicating whether the elements are self-contained.

: A dictionary of element_name to boolean values indicating whether the elements are self-contained.

Please see spatialdata.SpatialData.is_self_contained() for more information on the semantic of self-contained elements.

Get the paths of the elements in the SpatialData object.

: A list of paths of the elements in the SpatialData object.

: A list of paths of the elements in the SpatialData object.

The paths are relative to the root of the SpatialData object and are in the format “element_type/element_name”.

Get the paths of the elements saved in the Zarr store.

: A list of paths of the elements saved in the Zarr store.

: A list of paths of the elements saved in the Zarr store.

Filter the SpatialData by one (or a list of) coordinate system.

This returns a SpatialData object with the elements containing a transformation mapping to the specified coordinate system(s).

coordinate_system (str | list[str]) – The coordinate system(s) to filter by.

filter_tables (bool (default: True)) – If True (default), the tables will be filtered to only contain regions of an element belonging to the specified coordinate system(s).

include_orphan_tables (bool (default: False)) – If True (not default), include tables that do not annotate SpatialElement(s). Only has an effect if filter_tables is also set to True.

: The filtered SpatialData.

: The filtered SpatialData.

Generate elements within the SpatialData object.

This method generates elements in the SpatialData object (images, labels, points, shapes and tables)

Generator[tuple[str, str, DataArray | DataTree | GeoDataFrame | DataFrame | AnnData], None, None]

: A generator that yields tuples containing the name, description, and element objects themselves.

: A generator that yields tuples containing the name, description, and element objects themselves.

Generate spatial elements within the SpatialData object.

This method generates spatial elements (images, labels, points and shapes).

Generator[tuple[str, str, DataArray | DataTree | GeoDataFrame | DataFrame], None, None]

: A generator that yields tuples containing the element_type (string), name, and SpatialElement objects themselves.

: A generator that yields tuples containing the element_type (string), name, and SpatialElement objects themselves.

Get element from SpatialData object based on corresponding name.

key (str) – The key to lookup in the spatial elements.

default_value (DataArray | DataTree | GeoDataFrame | DataFrame | AnnData | None (default: None)) – The default value (a SpatialElement or a table) to return if the key is not found. Default is None.

DataArray | DataTree | GeoDataFrame | DataFrame | AnnData | None

: The SpatialData element associated with the given key, if found. Otherwise, the default value is returned.

: The SpatialData element associated with the given key, if found. Otherwise, the default value is returned.

Retrieve a specific key from sdata.attrs and return it in the specified format.

key (str) – The key to retrieve from the attrs.

return_as (Optional[Literal['dict', 'json', 'df']] (default: None)) – The format in which to return the data. Options are ‘dict’, ‘json’, ‘df’. If None, the function returns the data in its original format.

sep (str (default: '_')) – Separator for nested keys in flattened data. Defaults to “_”.

flatten (bool (default: True)) – If True, flatten the data if it is a mapping. Defaults to True.

dict[str, Any] | str | DataFrame

: The data associated with the specified key, returned in the specified format. The format can be a dictionary, JSON string, or Pandas DataFrame, depending on the value of return_as.

: The data associated with the specified key, returned in the specified format. The format can be a dictionary, JSON string, or Pandas DataFrame, depending on the value of return_as.

Check if the data is backed by a Zarr storage or if it is in-memory.

Check if an object is self-contained; self-contained objects have a simpler disk storage layout.

A SpatialData object is said to be self-contained if all its SpatialElements or AnnData tables are self-contained. A SpatialElement or AnnData table is said to be self-contained when it does not depend on a Dask computational graph (i.e. it is not “lazy”) or when it is Dask-backed and each file that is read in the Dask computational graph is contained within the Zarr store associated with the SpatialElement.

Currently, Points, Labels and Images are always represented lazily, while Shapes and Tables are always in-memory. Therefore, the latter are always self-contained.

Printing a SpatialData object will show if any of its elements are not self-contained.

element_name (str | None (default: None)) – The name of the element to check. If None, the SpatialData object is checked instead.

: A boolean value indicating whether the SpatialData object is self-contained.

: A boolean value indicating whether the SpatialData object is self-contained.

Generally, it is preferred to work with self-contained SpatialData objects; working with non-self-contained SpatialData objects is possible but requires more care when performing IO operations:

Non-self-contained elements depend on files outside the Zarr store associated with the SpatialData object. Therefore, changes on these external files (such as deletion), will be reflected in the SpatialData object.

When calling write_element() and write_element() metadata, the changes will be applied to the Zarr store associated with the SpatialData object, not on the external files.

Locate a SpatialElement within the SpatialData object and returns its Zarr paths relative to the root.

element (DataArray | DataTree | GeoDataFrame | DataFrame) – The queried SpatialElement

: A list of Zarr paths of the element relative to the root (multiple copies of the same element are allowed). The list is empty if the element is not present.

: A list of Zarr paths of the element relative to the root (multiple copies of the same element are allowed). The list is empty if the element is not present.

Rename coordinate systems.

rename_dict (dict[str, str]) – A dictionary mapping old coordinate system names to new coordinate system names.

The method does not allow to rename a coordinate system into an existing one, unless the existing one is also renamed in the same call.

Set the channel names for an image SpatialElement in the SpatialData object.

This method will overwrite the element in memory with the same element, but with new channel names. If ‘write` is ‘True’, this method assumes that the SpatialData object and the element are already stored on disk as it will also overwrite the channel names metadata on disk. If you do not want to overwrite the element on disk, or it is not stored, set write to False (default).

element_name (str) – Name of the image SpatialElement.

channel_names (str | list[str]) – The channel names to be assigned to the c dimension of the image SpatialElement.

write (bool (default: False)) – Whether to overwrite the channel metadata on disk (lightweight operation). This will not rewrite the pixel data itself (heavy operation).

Set the SpatialElement annotation target of a given AnnData table.

table_name (str) – The name of the table to set the annotation target for.

region (str | Series | list[str]) – The name of the target element for the annotation. This can either be a string or a pandas Series object.

region_key (None | str (default: None)) – The region key for the annotation. If not specified, defaults to None which means the currently set region key is reused.

instance_key (None | str (default: None)) – The instance key for the annotation. If not specified, defaults to None which means the currently set instance key is reused.

ValueError – If the annotation SpatialElement target is not present in the SpatialData object.

TypeError – If no current annotation metadata is found and both region_key and instance_key are not specified.

Before calling this function, you may need to replace the values of the region_key column, or add a new region_key column. For example, by calling: sdata[“table”].obs[“region”] = “my_new_instances”.

Subset the SpatialData object.

element_names (list[str]) – The names of the element_names to subset. If the element_name is the name of a table, this table would be completely included in the subset even if filter_table is True.

filter_table – If True (default), the table is filtered to only contain rows that are annotating regions contained within the element_names.

include_orphan_tables (bool (default: False)) – If True (not default), include tables that do not annotate SpatialElement(s). Only has an effect if filter_tables is also set to True.

: The subsetted SpatialData object.

: The subsetted SpatialData object.

Transform an element to a given coordinate system.

element_name (str) – The name of the element to transform.

target_coordinate_system (str) – The target coordinate system.

maintain_positioning (bool (default: False)) – Default False (most common use case). If True, the data will be transformed but a transformation will be added so that the positioning of the data in the target coordinate system will not change. If you want to align datasets to a common coordinate system you should use the default value.

DataArray | DataTree | GeoDataFrame | DataFrame

: The transformed element.

: The transformed element.

Transform the SpatialData to a given coordinate system.

target_coordinate_system (str) – The target coordinate system.

maintain_positioning (bool (default: False)) – Default False (most common use case). If True, the data will be transformed but a transformation will be added so that the positioning of the data in the target coordinate system will not change. If you want to align datasets to a common coordinate system you should use the default value.

: The transformed SpatialData.

: The transformed SpatialData.

Validate the presence of the annotation target of a SpatialData table in the SpatialData object.

This method validates a table in the SpatialData object to ensure that if annotation metadata is present, the annotation target (SpatialElement) is present in the SpatialData object, the dtypes of the instance key column in the table and the annotation target do not match. Otherwise, a warning is raised.

table (AnnData) – The table potentially annotating a SpatialElement

UserWarning – If the table is annotating elements not present in the SpatialData object.

UserWarning – The dtypes of the instance key column in the table and the annotation target do not match.

Write the SpatialData object to a Zarr store.

file_path (str | Path) – The path to the Zarr store to write to.

overwrite (bool (default: False)) – If True, overwrite the Zarr store if it already exists. If False, write() will fail if the Zarr store already exists.

consolidate_metadata (bool (default: True)) – If True, triggers zarr.convenience.consolidate_metadata(), which writes all the metadata in a single file at the root directory of the store. This makes the data cloud accessible, which is required for certain cloud stores (such as S3).

update_sdata_path (bool (default: True)) – Whether to update the path attribute of the SpatialData object to file_path after a successful write (default yes). Here are the implications. If True, and if the SpatialData object has dask-backed elements, the object will become “notself-contained” because the dask-backed element will have a path that is different from the new sdata.path attribute (now equal to file_path). By re-reading the object from disk, the object will become self-contained again. If False, the SpatialData object will keep its current path attribute, meaning that callingsdata.write_element(), sdata.write_attrs(), … will write the data to the current sdata.path location, not to the file_path location. Please consult spatialdata.SpatialData.is_self_contained() for more information on the implications of working with self-contained and non-self-contained SpatialData objects.

Whether to update the path attribute of the SpatialData object to file_path after a successful write (default yes). Here are the implications.

self-contained” because the dask-backed element will have a path that is different from the new sdata.path attribute (now equal to file_path). By re-reading the object from disk, the object will become self-contained again.

sdata.write_element(), sdata.write_attrs(), … will write the data to the current sdata.path location, not to the file_path location.

Please consult spatialdata.SpatialData.is_self_contained() for more information on the implications of working with self-contained and non-self-contained SpatialData objects.

sdata_formats (RasterFormatV01 | RasterFormatV02 | RasterFormatV03 | ShapesFormatV01 | ShapesFormatV02 | ShapesFormatV03 | PointsFormatV01 | PointsFormatV02 | TablesFormatV01 | TablesFormatV02 | SpatialDataContainerFormatV01 | SpatialDataContainerFormatV02 | list[RasterFormatV01 | RasterFormatV02 | RasterFormatV03 | ShapesFormatV01 | ShapesFormatV02 | ShapesFormatV03 | PointsFormatV01 | PointsFormatV02 | TablesFormatV01 | TablesFormatV02 | SpatialDataContainerFormatV01 | SpatialDataContainerFormatV02] | None (default: None)) – The format to use for writing the elements of the SpatialData object. It is recommended to leave this parameter equal to None (default to latest format for all the elements). If not None, it must be either a format for an element, or a list of formats. For example it can be a subset of the following list [RasterFormatVXX(), ShapesFormatVXX(), PointsFormatVXX(), TablesFormatVXX()]. (XX denote the version number, and should be replaced with the respective format; the version numbers can differ across elements). By default, the latest format is used for all elements, i.e. CurrentRasterFormat, CurrentShapesFormat, CurrentPointsFormat, CurrentTablesFormat. Also, by default, if a format for the SpatialData “container” object (i.e. SpatialDataContainerFormatVXX) is specified, but the format for some elements is unspecified, the element formats will be set to the latest element format compatible with the specified SpatialData container format. All the formats and relationships between them are defined in spatialdata._io.format.py.

Write channel names to disk for a single image element, or for all image elements, without rewriting the data.

element_name (str | None (default: None)) – The name of the element to write the channel names of. If None, write the channel names of all image elements.

Write a single element, or a list of elements, to the Zarr store used for backing.

The element must already be present in the SpatialData object.

element_name (str | list[str]) – The name(s) of the element(s) to write.

overwrite (bool (default: False)) – If True, overwrite the element if it already exists.

sdata_formats (RasterFormatV01 | RasterFormatV02 | RasterFormatV03 | ShapesFormatV01 | ShapesFormatV02 | ShapesFormatV03 | PointsFormatV01 | PointsFormatV02 | TablesFormatV01 | TablesFormatV02 | SpatialDataContainerFormatV01 | SpatialDataContainerFormatV02 | list[RasterFormatV01 | RasterFormatV02 | RasterFormatV03 | ShapesFormatV01 | ShapesFormatV02 | ShapesFormatV03 | PointsFormatV01 | PointsFormatV02 | TablesFormatV01 | TablesFormatV02 | SpatialDataContainerFormatV01 | SpatialDataContainerFormatV02] | None (default: None)) – It is recommended to leave this parameter equal to None. See more details in the documentation ofSpatialData.write().

If you pass a list of names, the elements will be written one by one. If an error occurs during the writing of an element, the writing of the remaining elements will not be attempted.

Write the metadata of a single element, or of all elements, to the Zarr store, without rewriting the data.

Currently only the transformations and the consolidated metadata can be re-written without re-writing the data.

Future versions of SpatialData will support writing the following metadata without requiring a rewrite of the data:

.uns[‘spatialdata_attrs’] metadata for AnnData;

.attrs[‘spatialdata_attrs’] metadata for DaskDataFrame;

OMERO metadata for the channel name of images.

element_name (str | None (default: None)) – The name of the element to write. If None, write the metadata of all elements.

consolidate_metadata (bool | None (default: None)) – If True, consolidate the metadata to more easily support remote reading. By default write the metadata only if the metadata was already consolidated.

write_attrs (bool (default: True)) – If True, write the SpatialData.attrs metadata to the root of the Zarr store.

sdata_format (SpatialDataContainerFormatV01 | SpatialDataContainerFormatV02 | None (default: None)) – The format to use for writing the metadata of the SpatialData object. See more details in the documentation of SpatialData.write().

When using the methods write() and write_element(), the metadata is written automatically.

Write transformations to disk for a single element, or for all elements, without rewriting the data.

element_name (str | None (default: None)) – The name of the element to write. If None, write the transformations of all elements.

Dictionary of global attributes on this SpatialData object.

Operations on SpatialData objects such as subset(), query(), …, will pass the .attrs by reference. If you want to modify the .attrs without affecting the original object, you should either use copy.deepcopy(sdata.attrs) or eventually copy the SpatialData object using spatialdata.deepcopy().

Return images as a Dict of name to image data.

Return labels as a Dict of name to label data.

Path to the Zarr storage.

Return points as a Dict of name to point data.

An accessor to the query operations.

spatialdata.bounding_box_query, spatialdata.polygon_query

Return shapes as a Dict of name to shape data.

Return tables dictionary.

dict[str, AnnData] Either the empty dictionary or a dictionary with as values the strings representing the table names and as values the AnnData tables themselves.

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
SpatialData.init_from_elements()
```

Example 4 (unknown):
```unknown
SpatialData.get_annotated_regions()
```

Example 5 (unknown):
```unknown
SpatialData.get_instance_key_column()
```

Example 6 (unknown):
```unknown
SpatialData.get_region_key_column()
```

Example 7 (unknown):
```unknown
SpatialData.read()
```

Example 8 (python):
```python
SpatialData.update_annotated_regions_metadata()
```

Example 9 (unknown):
```unknown
SpatialData.aggregate()
```

Example 10 (unknown):
```unknown
SpatialData.delete_element_from_disk()
```

Example 11 (unknown):
```unknown
SpatialData.elements_are_self_contained()
```

Example 12 (unknown):
```unknown
SpatialData.elements_paths_in_memory()
```

Example 13 (unknown):
```unknown
SpatialData.elements_paths_on_disk()
```

Example 14 (unknown):
```unknown
SpatialData.filter_by_coordinate_system()
```

Example 15 (unknown):
```unknown
SpatialData.gen_elements()
```

Example 16 (unknown):
```unknown
SpatialData.gen_spatial_elements()
```

Example 17 (unknown):
```unknown
SpatialData.get()
```

Example 18 (unknown):
```unknown
SpatialData.get_attrs()
```

Example 19 (unknown):
```unknown
SpatialData.is_backed()
```

Example 20 (unknown):
```unknown
SpatialData.is_self_contained()
```

Example 21 (unknown):
```unknown
SpatialData.locate_element()
```

Example 22 (unknown):
```unknown
SpatialData.rename_coordinate_systems()
```

Example 23 (unknown):
```unknown
SpatialData.set_channel_names()
```

Example 24 (unknown):
```unknown
SpatialData.set_table_annotates_spatialelement()
```

Example 25 (unknown):
```unknown
SpatialData.subset()
```

Example 26 (unknown):
```unknown
SpatialData.transform_element_to_coordinate_system()
```

Example 27 (unknown):
```unknown
SpatialData.transform_to_coordinate_system()
```

Example 28 (unknown):
```unknown
SpatialData.validate_table_in_spatialdata()
```

Example 29 (unknown):
```unknown
SpatialData.write()
```

Example 30 (unknown):
```unknown
SpatialData.write_channel_names()
```

Example 31 (unknown):
```unknown
SpatialData.write_element()
```

Example 32 (python):
```python
SpatialData.write_metadata()
```

Example 33 (unknown):
```unknown
SpatialData.write_transformations()
```

Example 34 (unknown):
```unknown
SpatialData.attrs
```

Example 35 (unknown):
```unknown
SpatialData.images
```

Example 36 (unknown):
```unknown
SpatialData.labels
```

Example 37 (unknown):
```unknown
SpatialData.path
```

Example 38 (unknown):
```unknown
SpatialData.points
```

Example 39 (unknown):
```unknown
SpatialData.query
```

Example 40 (python):
```python
SpatialData.shapes
```

Example 41 (unknown):
```unknown
SpatialData.tables
```

Example 42 (unknown):
```unknown
anndata.AnnData
```

Example 43 (unknown):
```unknown
geopandas.GeoDataFrame
```

Example 44 (unknown):
```unknown
xarray.DataArray
```

Example 45 (unknown):
```unknown
Image2DModel
```

Example 46 (unknown):
```unknown
Image3DModel
```

Example 47 (unknown):
```unknown
Labels2DModel
```

Example 48 (unknown):
```unknown
Labels3DModel
```

Example 49 (unknown):
```unknown
PointsModel
```

Example 50 (unknown):
```unknown
ShapesModel
```

Example 51 (unknown):
```unknown
Image2DModel
```

Example 52 (unknown):
```unknown
Image3DModel
```

Example 53 (unknown):
```unknown
Labels2DModel
```

Example 54 (unknown):
```unknown
Labels3DModel
```

Example 55 (unknown):
```unknown
PointsModel
```

Example 56 (unknown):
```unknown
GeoDataFrame
```

Example 57 (unknown):
```unknown
ShapesModel
```

Example 58 (unknown):
```unknown
xarray.DataArray
```

Example 59 (unknown):
```unknown
datatree.DataTree
```

Example 60 (unknown):
```unknown
dask.dataframe.DataFrame
```

Example 61 (unknown):
```unknown
geopandas.GeoDataFrame
```

Example 62 (unknown):
```unknown
anndata.AnnData
```

Example 63 (unknown):
```unknown
GeoDataFrame
```

Example 64 (unknown):
```unknown
SpatialData
```

Example 65 (unknown):
```unknown
SpatialData
```

Example 66 (unknown):
```unknown
SpatialData
```

Example 67 (unknown):
```unknown
spatialdata.aggregate()
```

Example 68 (unknown):
```unknown
values_sdata
```

Example 69 (unknown):
```unknown
spatialdata.aggregate()
```

Example 70 (unknown):
```unknown
spatialdata.SpatialData.is_self_contained()
```

Example 71 (unknown):
```unknown
SpatialData
```

Example 72 (unknown):
```unknown
GeoDataFrame
```

Example 73 (unknown):
```unknown
GeoDataFrame
```

Example 74 (unknown):
```unknown
GeoDataFrame
```

Example 75 (unknown):
```unknown
GeoDataFrame
```

Example 76 (unknown):
```unknown
write_element()
```

Example 77 (unknown):
```unknown
write_element()
```

Example 78 (unknown):
```unknown
GeoDataFrame
```

Example 79 (unknown):
```unknown
SpatialElement
```

Example 80 (unknown):
```unknown
SpatialData
```

Example 81 (unknown):
```unknown
SpatialData
```

Example 82 (unknown):
```unknown
SpatialElement
```

Example 83 (unknown):
```unknown
SpatialElement
```

Example 84 (unknown):
```unknown
SpatialData
```

Example 85 (unknown):
```unknown
GeoDataFrame
```

Example 86 (unknown):
```unknown
SpatialData
```

Example 87 (unknown):
```unknown
SpatialData
```

Example 88 (python):
```python
zarr.convenience.consolidate_metadata()
```

Example 89 (unknown):
```unknown
SpatialData
```

Example 90 (unknown):
```unknown
SpatialData
```

Example 91 (unknown):
```unknown
SpatialData
```

Example 92 (unknown):
```unknown
sdata.write_element()
```

Example 93 (unknown):
```unknown
sdata.write_attrs()
```

Example 94 (unknown):
```unknown
spatialdata.SpatialData.is_self_contained()
```

Example 95 (unknown):
```unknown
RasterFormatV01
```

Example 96 (unknown):
```unknown
RasterFormatV02
```

Example 97 (unknown):
```unknown
RasterFormatV03
```

Example 98 (unknown):
```unknown
ShapesFormatV01
```

Example 99 (unknown):
```unknown
ShapesFormatV02
```

Example 100 (unknown):
```unknown
ShapesFormatV03
```

Example 101 (unknown):
```unknown
PointsFormatV01
```

Example 102 (unknown):
```unknown
PointsFormatV02
```

Example 103 (unknown):
```unknown
TablesFormatV01
```

Example 104 (unknown):
```unknown
TablesFormatV02
```

Example 105 (unknown):
```unknown
SpatialDataContainerFormatV01
```

Example 106 (unknown):
```unknown
SpatialDataContainerFormatV02
```

Example 107 (unknown):
```unknown
RasterFormatV01
```

Example 108 (unknown):
```unknown
RasterFormatV02
```

Example 109 (unknown):
```unknown
RasterFormatV03
```

Example 110 (unknown):
```unknown
ShapesFormatV01
```

Example 111 (unknown):
```unknown
ShapesFormatV02
```

Example 112 (unknown):
```unknown
ShapesFormatV03
```

Example 113 (unknown):
```unknown
PointsFormatV01
```

Example 114 (unknown):
```unknown
PointsFormatV02
```

Example 115 (unknown):
```unknown
TablesFormatV01
```

Example 116 (unknown):
```unknown
TablesFormatV02
```

Example 117 (unknown):
```unknown
SpatialDataContainerFormatV01
```

Example 118 (unknown):
```unknown
SpatialDataContainerFormatV02
```

Example 119 (unknown):
```unknown
SpatialData
```

Example 120 (unknown):
```unknown
[RasterFormatVXX(), ShapesFormatVXX(), PointsFormatVXX(), TablesFormatVXX()]
```

Example 121 (unknown):
```unknown
CurrentRasterFormat
```

Example 122 (unknown):
```unknown
CurrentShapesFormat
```

Example 123 (unknown):
```unknown
CurrentPointsFormat
```

Example 124 (unknown):
```unknown
CurrentTablesFormat
```

Example 125 (unknown):
```unknown
spatialdata._io.format.py
```

Example 126 (unknown):
```unknown
RasterFormatV01
```

Example 127 (unknown):
```unknown
RasterFormatV02
```

Example 128 (unknown):
```unknown
RasterFormatV03
```

Example 129 (unknown):
```unknown
ShapesFormatV01
```

Example 130 (unknown):
```unknown
ShapesFormatV02
```

Example 131 (unknown):
```unknown
ShapesFormatV03
```

Example 132 (unknown):
```unknown
PointsFormatV01
```

Example 133 (unknown):
```unknown
PointsFormatV02
```

Example 134 (unknown):
```unknown
TablesFormatV01
```

Example 135 (unknown):
```unknown
TablesFormatV02
```

Example 136 (unknown):
```unknown
SpatialDataContainerFormatV01
```

Example 137 (unknown):
```unknown
SpatialDataContainerFormatV02
```

Example 138 (unknown):
```unknown
RasterFormatV01
```

Example 139 (unknown):
```unknown
RasterFormatV02
```

Example 140 (unknown):
```unknown
RasterFormatV03
```

Example 141 (unknown):
```unknown
ShapesFormatV01
```

Example 142 (unknown):
```unknown
ShapesFormatV02
```

Example 143 (unknown):
```unknown
ShapesFormatV03
```

Example 144 (unknown):
```unknown
PointsFormatV01
```

Example 145 (unknown):
```unknown
PointsFormatV02
```

Example 146 (unknown):
```unknown
TablesFormatV01
```

Example 147 (unknown):
```unknown
TablesFormatV02
```

Example 148 (unknown):
```unknown
SpatialDataContainerFormatV01
```

Example 149 (unknown):
```unknown
SpatialDataContainerFormatV02
```

Example 150 (unknown):
```unknown
SpatialData.write()
```

Example 151 (unknown):
```unknown
SpatialDataContainerFormatV01
```

Example 152 (unknown):
```unknown
SpatialDataContainerFormatV02
```

Example 153 (unknown):
```unknown
SpatialData
```

Example 154 (unknown):
```unknown
SpatialData.write()
```

Example 155 (unknown):
```unknown
write_element()
```

Example 156 (unknown):
```unknown
copy.deepcopy(sdata.attrs)
```

Example 157 (unknown):
```unknown
spatialdata.deepcopy()
```

Example 158 (unknown):
```unknown
>>> sdata.query.bounding_box_query(...)
>>> sdata.query.polygon_query(...)
```

Example 159 (unknown):
```unknown
spatialdata.bounding_box_query
```

Example 160 (unknown):
```unknown
spatialdata.polygon_query
```

Example 161 (unknown):
```unknown
SpatialData
```

Example 162 (unknown):
```unknown
SpatialData.init_from_elements()
```

Example 163 (unknown):
```unknown
SpatialData.get_annotated_regions()
```

Example 164 (unknown):
```unknown
SpatialData.get_instance_key_column()
```

Example 165 (unknown):
```unknown
SpatialData.get_region_key_column()
```

Example 166 (unknown):
```unknown
SpatialData.read()
```

Example 167 (python):
```python
SpatialData.update_annotated_regions_metadata()
```

Example 168 (unknown):
```unknown
SpatialData.aggregate()
```

Example 169 (unknown):
```unknown
SpatialData.delete_element_from_disk()
```

Example 170 (unknown):
```unknown
SpatialData.elements_are_self_contained()
```

Example 171 (unknown):
```unknown
SpatialData.elements_paths_in_memory()
```

Example 172 (unknown):
```unknown
SpatialData.elements_paths_on_disk()
```

Example 173 (unknown):
```unknown
SpatialData.filter_by_coordinate_system()
```

Example 174 (unknown):
```unknown
SpatialData.gen_elements()
```

Example 175 (unknown):
```unknown
SpatialData.gen_spatial_elements()
```

Example 176 (unknown):
```unknown
SpatialData.get()
```

Example 177 (unknown):
```unknown
SpatialData.get_attrs()
```

Example 178 (unknown):
```unknown
SpatialData.is_backed()
```

Example 179 (unknown):
```unknown
SpatialData.is_self_contained()
```

Example 180 (unknown):
```unknown
SpatialData.locate_element()
```

Example 181 (unknown):
```unknown
SpatialData.rename_coordinate_systems()
```

Example 182 (unknown):
```unknown
SpatialData.set_channel_names()
```

Example 183 (unknown):
```unknown
SpatialData.set_table_annotates_spatialelement()
```

Example 184 (unknown):
```unknown
SpatialData.subset()
```

Example 185 (unknown):
```unknown
SpatialData.transform_element_to_coordinate_system()
```

Example 186 (unknown):
```unknown
SpatialData.transform_to_coordinate_system()
```

Example 187 (unknown):
```unknown
SpatialData.validate_table_in_spatialdata()
```

Example 188 (unknown):
```unknown
SpatialData.write()
```

Example 189 (unknown):
```unknown
SpatialData.write_channel_names()
```

Example 190 (unknown):
```unknown
SpatialData.write_element()
```

Example 191 (python):
```python
SpatialData.write_metadata()
```

Example 192 (unknown):
```unknown
SpatialData.write_transformations()
```

Example 193 (unknown):
```unknown
SpatialData.attrs
```

Example 194 (unknown):
```unknown
SpatialData.images
```

Example 195 (unknown):
```unknown
SpatialData.labels
```

Example 196 (unknown):
```unknown
SpatialData.path
```

Example 197 (unknown):
```unknown
SpatialData.points
```

Example 198 (unknown):
```unknown
SpatialData.query
```

Example 199 (python):
```python
SpatialData.shapes
```

Example 200 (unknown):
```unknown
SpatialData.tables
```

---

## Testing utilities — spatialdata

**URL:** http://127.0.0.1:9179/en/stable/api/testing.html

**Contents:**
- Testing utilities
- Contents
- Testing utilities#

Compare two SpatialData objects and assert that they are identical.

sdata0 (SpatialData) – The first SpatialData object.

sdata1 (SpatialData) – The second SpatialData object.

check_transformations (bool (default: True)) – Whether to check if the transformations are identical, for each element.

check_metadata (bool (default: True)) – Whether to check if the metadata is identical, for each element.

AssertionError – If the two SpatialData objects are not identical.

If check_metadata is True but check_transformations is False, the metadata will be compared with the exclusion of the transformations.

With the current implementation, the transformations Translate([1.0, 2.0], axes=(‘x’, ‘y’)) and Translate([2.0, 1.0], axes=(‘y’, ‘x’)) are considered different. A quick way to avoid an error in this case is to use the check_transformations=False parameter.

Compare two elements (two SpatialElements or two tables) and assert that they are identical.

element0 (DataArray | DataTree | GeoDataFrame | DataFrame | AnnData) – The first element.

element1 (DataArray | DataTree | GeoDataFrame | DataFrame | AnnData) – The second element.

check_transformations (bool (default: True)) – Whether to check if the transformations of the elements are identical.

check_metadata (bool (default: True)) – Whether to check if the metadata of the elements is identical.

AssertionError – If the two elements are not identical.

Please see spatialdata.testing.assert_spatial_data_objects_are_identical() for additional comments.

Compare two dictionaries of elements and assert that they are identical (except for the order of the keys).

The dictionaries of elements can be obtained from a SpatialData object using the .shapes, .labels, .points, .images and .tables properties.

elements0 (Images | Labels | Shapes | Points | Tables) – The first dictionary of elements.

elements1 (Images | Labels | Shapes | Points | Tables) – The second dictionary of elements.

check_transformations (bool (default: True)) – Whether to check if the transformations are identical, for each element.

check_metadata (bool (default: True)) – Whether to check if the metadata is identical, for each element.

AssertionError – If the two dictionaries of elements are not identical.

Please see spatialdata.testing.assert_spatial_data_objects_are_identical() for additional comments.

Data formats (advanced)

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
SpatialData
```

Example 2 (unknown):
```unknown
assert_spatial_data_objects_are_identical()
```

Example 3 (unknown):
```unknown
assert_elements_are_identical()
```

Example 4 (unknown):
```unknown
assert_elements_dict_are_identical()
```

Example 5 (unknown):
```unknown
SpatialData
```

Example 6 (unknown):
```unknown
SpatialData
```

Example 7 (python):
```python
check_metadata
```

Example 8 (unknown):
```unknown
check_transformations
```

Example 9 (unknown):
```unknown
GeoDataFrame
```

Example 10 (unknown):
```unknown
GeoDataFrame
```

Example 11 (unknown):
```unknown
spatialdata.testing.assert_spatial_data_objects_are_identical()
```

Example 12 (unknown):
```unknown
spatialdata.testing.assert_spatial_data_objects_are_identical()
```

Example 13 (unknown):
```unknown
assert_spatial_data_objects_are_identical()
```

Example 14 (unknown):
```unknown
assert_elements_are_identical()
```

Example 15 (unknown):
```unknown
assert_elements_dict_are_identical()
```

---

## Tutorials — spatialdata

**URL:** http://127.0.0.1:9179/en_latest_tutorials_notebooks_notebooks.html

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

---

## Input/Output — spatialdata

**URL:** http://127.0.0.1:9179/en_latest_api_io.html

**Contents:**
- Input/Output
- Contents
- Input/Output#

To read the data from a specific technology (e.g., Xenium, MERSCOPE, …), you can use any of the spatialdata-io readers.

Read a SpatialData dataset from a zarr store (on-disk or remote).

store (str | Path) – Path to the zarr store (on-disk or remote).

selection (None | tuple[str] (default: None)) – List of elements to read from the zarr store (images, labels, points, shapes, table). If None, all elements are read.

on_bad_files (Literal[<BadFileHandleMethod.ERROR: 'error'>, <BadFileHandleMethod.WARN: 'warn'>] (default: <BadFileHandleMethod.ERROR: 'error'>)) – Specifies what to do upon encountering a bad file, e.g. corrupted, invalid or missing files. Allowed values are : ’error’, raise an exception when a bad file is encountered. Reading aborts immediately with an error. ’warn’, raise a warning when a bad file is encountered and skip that file. A SpatialData object is returned containing only elements that could be read. Failures can only be determined from the warnings.

Specifies what to do upon encountering a bad file, e.g. corrupted, invalid or missing files. Allowed values are :

’error’, raise an exception when a bad file is encountered. Reading aborts immediately with an error.

’warn’, raise a warning when a bad file is encountered and skip that file. A SpatialData object is returned containing only elements that could be read. Failures can only be determined from the warnings.

: A SpatialData object.

: A SpatialData object.

Get the backing files that appear in the Dask computational graph of an element/any element of a SpatialData object.

element (SpatialData | DataArray | DataTree | GeoDataFrame | DataFrame | AnnData) – The element to get the backing files from.

: List of backing files.

: List of backing files.

It is possible for lazy objects to be constructed from multiple files.

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
SpatialData
```

Example 2 (unknown):
```unknown
read_zarr()
```

Example 3 (unknown):
```unknown
get_dask_backing_files()
```

Example 4 (unknown):
```unknown
<BadFileHandleMethod.ERROR: 'error'>
```

Example 5 (unknown):
```unknown
<BadFileHandleMethod.WARN: 'warn'>
```

Example 6 (unknown):
```unknown
<BadFileHandleMethod.ERROR: 'error'>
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
GeoDataFrame
```

Example 10 (unknown):
```unknown
read_zarr()
```

Example 11 (unknown):
```unknown
get_dask_backing_files()
```

---

## Input/Output — spatialdata

**URL:** http://127.0.0.1:9179/en/stable/api/io.html

**Contents:**
- Input/Output
- Contents
- Input/Output#

To read the data from a specific technology (e.g., Xenium, MERSCOPE, …), you can use any of the spatialdata-io readers.

Read a SpatialData dataset from a zarr store (on-disk or remote).

store (str | Path) – Path to the zarr store (on-disk or remote).

selection (None | tuple[str] (default: None)) – List of elements to read from the zarr store (images, labels, points, shapes, table). If None, all elements are read.

on_bad_files (Literal[<BadFileHandleMethod.ERROR: 'error'>, <BadFileHandleMethod.WARN: 'warn'>] (default: <BadFileHandleMethod.ERROR: 'error'>)) – Specifies what to do upon encountering a bad file, e.g. corrupted, invalid or missing files. Allowed values are : ’error’, raise an exception when a bad file is encountered. Reading aborts immediately with an error. ’warn’, raise a warning when a bad file is encountered and skip that file. A SpatialData object is returned containing only elements that could be read. Failures can only be determined from the warnings.

Specifies what to do upon encountering a bad file, e.g. corrupted, invalid or missing files. Allowed values are :

’error’, raise an exception when a bad file is encountered. Reading aborts immediately with an error.

’warn’, raise a warning when a bad file is encountered and skip that file. A SpatialData object is returned containing only elements that could be read. Failures can only be determined from the warnings.

: A SpatialData object.

: A SpatialData object.

Get the backing files that appear in the Dask computational graph of an element/any element of a SpatialData object.

element (SpatialData | DataArray | DataTree | GeoDataFrame | DataFrame | AnnData) – The element to get the backing files from.

: List of backing files.

: List of backing files.

It is possible for lazy objects to be constructed from multiple files.

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
SpatialData
```

Example 2 (unknown):
```unknown
read_zarr()
```

Example 3 (unknown):
```unknown
get_dask_backing_files()
```

Example 4 (unknown):
```unknown
<BadFileHandleMethod.ERROR: 'error'>
```

Example 5 (unknown):
```unknown
<BadFileHandleMethod.WARN: 'warn'>
```

Example 6 (unknown):
```unknown
<BadFileHandleMethod.ERROR: 'error'>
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
GeoDataFrame
```

Example 10 (unknown):
```unknown
read_zarr()
```

Example 11 (unknown):
```unknown
get_dask_backing_files()
```

---

## Integrate/aggregate signals across spatial layers — spatialdata

**URL:** http://127.0.0.1:9179/en/stable/tutorials/notebooks/notebooks/examples/aggregation.html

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
- Further topics#
  - Aggregating data from different locations#
    - Aggregating from var#
    - Aggregation from obs#
    - Aggregation from a GeoDataFrame column#
  - spatialdata.aggregate() (function) vs SpatialData.aggregate() (method)#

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

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
SpatialData
```

Example 2 (unknown):
```unknown
GeoDataFrame
```

Example 3 (unknown):
```unknown
spatialdata.aggregate()
```

Example 4 (unknown):
```unknown
SpatialData.aggregate()
```

Example 5 (unknown):
```unknown
%load_ext autoreload
%autoreload 2

%load_ext jupyter_black
```

Example 6 (python):
```python
import spatialdata
import spatialdata_plot  # noqa: F401
```

Example 7 (python):
```python
sdata = spatialdata.read_zarr("./mouse_liver.zarr")

print(sdata)
```

Example 8 (unknown):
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

Example 9 (python):
```python
import matplotlib.pyplot as plt


def crop(sdata):
    return sdata.query.bounding_box(
        min_coordinate=[2000, 2000], max_coordinate=[3000, 3000], axes=("x", "y"), target_coordinate_system="global"
    )


fig, axs = plt.subplots(ncols=3, figsize=(12, 3))

crop(sdata).pl.render_images("raw_image").pl.show(ax=axs[0])
crop(sdata).pl.render_labels("segmentation_mask").pl.render_shapes(
    "nucleus_boundaries", fill_alpha=0, outline_alpha=1, outline_width=1
).pl.show(ax=axs[1])
crop(sdata).pl.render_points("transcripts").pl.show(ax=axs[2])
```

Example 10 (python):
```python
INFO     Using 'datashader' backend with 'None' as reduction method to speed up plotting. Depending on the         
         reduction method, the value range of the plot might change. Set method to 'matplotlib' do disable this    
         behaviour.
```

Example 11 (unknown):
```unknown
spatialdata.vectorize()
```

Example 12 (unknown):
```unknown
spatialdata.rasterize()
```

Example 13 (unknown):
```unknown
spatialdata.aggregate
```

Example 14 (unknown):
```unknown
spatialdata.SpatialData.aggregate
```

Example 15 (unknown):
```unknown
values_sdata
```

Example 16 (unknown):
```unknown
sdata_im = sdata.aggregate(values="raw_image", by="segmentation_mask", agg_func="mean")
```

Example 17 (unknown):
```unknown
SpatialData
```

Example 18 (unknown):
```unknown
spatialdata-plot
```

Example 19 (unknown):
```unknown
sdata_im["table"].var_names
```

Example 20 (unknown):
```unknown
Index(['channel_0_mean'], dtype='object')
```

Example 21 (python):
```python
fig, axs = plt.subplots(ncols=2, figsize=(8, 3))
crop(sdata).pl.render_images("raw_image", cmap="viridis", channel=0).pl.show(ax=axs[0])
crop(sdata_im).pl.render_labels(color="channel_0_mean", fill_alpha=0.5).pl.show(ax=axs[1])
```

Example 22 (unknown):
```unknown
sdata["transcripts"].compute()
```

Example 23 (unknown):
```unknown
some_genes = sdata["transcripts"].gene.cat.as_known().compute().astype("str").unique()[:20].tolist()
some_genes
```

Example 24 (unknown):
```unknown
['Adgre1',
 'Atp6v0d2',
 'Stab2',
 'Spp1',
 'Igfbp3',
 'Lhx6',
 'Grip1',
 'Cx3cr1',
 'Vsig4',
 'F13a1',
 'Epcam',
 'Spn',
 'Itgb7',
 'Mfap4',
 'Pecam1',
 'Siglech',
 'Cd14',
 'Prox1',
 'Mafb',
 'Myh11']
```

Example 25 (unknown):
```unknown
crop(sdata).pl.render_points(color="gene", groups=some_genes).pl.render_shapes(
    "nucleus_boundaries", fill_alpha=0.6
).pl.show()
```

Example 26 (unknown):
```unknown
sdata_shapes = sdata.aggregate(values="transcripts", by="nucleus_boundaries", value_key="gene", agg_func="count")
sdata_shapes
```

Example 27 (unknown):
```unknown
SpatialData object
├── Shapes
│     └── 'nucleus_boundaries': GeoDataFrame shape: (3375, 1) (2D shapes)
└── Tables
      └── 'table': AnnData (3375, 100)
with coordinate systems:
    ▸ 'global', with elements:
        nucleus_boundaries (Shapes)
```

Example 28 (python):
```python
ax = plt.gca()
crop(sdata).pl.render_points(color="gene", groups="Adgre1").pl.show(ax=ax)
crop(sdata_shapes).pl.render_shapes(color="Adgre1", cmap="viridis", fill_alpha=0.7).pl.show(ax=ax)
```

Example 29 (unknown):
```unknown
GeoDataFrame
```

Example 30 (unknown):
```unknown
get_extent()
```

Example 31 (unknown):
```unknown
ShapesModel.parse()
```

Example 32 (python):
```python
from spatialdata import get_extent

extent = get_extent(sdata)
extent
```

Example 33 (python):
```python
{'y': (np.float64(0.0), np.float64(6432.0)),
 'x': (np.float64(0.0), np.float64(6432.0))}
```

Example 34 (python):
```python
import numpy as np
from geopandas import GeoDataFrame
from shapely.geometry import Polygon
from spatialdata.models import ShapesModel


def make_checkboard_grid(x_min: float, x_max: float, y_min: float, y_max: float, n_cells_x, n_cells_y) -> GeoDataFrame:
    x_cell_size = (x_max - x_min) / n_cells_x
    y_cell_size = (y_max - y_min) / n_cells_y

    grid = []
    for x0 in np.arange(x_min, x_max, x_cell_size):
        for y0 in np.arange(y_min, y_max, y_cell_size):
            cell = Polygon(
                [(x0, y0), (x0 + x_cell_size, y0), (x0 + x_cell_size, y0 + y_cell_size), (x0, y0 + y_cell_size)]
            )
            grid.append(cell)

    grid_gdf = GeoDataFrame(grid, columns=["geometry"])
    return ShapesModel.parse(grid_gdf)
```

Example 35 (unknown):
```unknown
checkboard_grid_gdf = make_checkboard_grid(
    x_min=extent["x"][0].item(),
    x_max=extent["x"][1].item(),
    y_min=extent["y"][0].item(),
    y_max=extent["y"][1].item(),
    n_cells_x=20,
    n_cells_y=20,
)
checkboard_grid_gdf.boundary.plot()
```

Example 36 (unknown):
```unknown
sdata["checkboard_grid"] = checkboard_grid_gdf
```

Example 37 (python):
```python
def make_hexagonal_grid(x_min: float, x_max: float, y_min: float, y_max: float, n_cells_x, n_cells_y) -> GeoDataFrame:
    x_hex_size = (x_max - x_min) / (n_cells_x * 3 / 2)
    y_hex_size = (y_max - y_min) / (n_cells_y * np.sqrt(3))

    grid = []

    for i in range(n_cells_x):
        for j in range(n_cells_y):
            x_offset = i * 3 / 2 * x_hex_size
            y_offset = j * np.sqrt(3) * y_hex_size

            # offset every other column
            if i % 2 == 1:
                y_offset += np.sqrt(3) / 2 * y_hex_size

            # create a hexagon
            hexagon = Polygon(
                [
                    (x_offset, y_offset),
                    (x_offset + x_hex_size / 2, y_offset + np.sqrt(3) / 2 * y_hex_size),
                    (x_offset + x_hex_size * 3 / 2, y_offset + np.sqrt(3) / 2 * y_hex_size),
                    (x_offset + x_hex_size * 2, y_offset),
                    (x_offset + x_hex_size * 3 / 2, y_offset - np.sqrt(3) / 2 * y_hex_size),
                    (x_offset + x_hex_size / 2, y_offset - np.sqrt(3) / 2 * y_hex_size),
                    (x_offset, y_offset),
                ]
            )
            grid.append(hexagon)

    grid_gdf = GeoDataFrame(grid, columns=["geometry"])
    return ShapesModel.parse(grid_gdf)
```

Example 38 (unknown):
```unknown
hexagonal_grid_gdf = make_hexagonal_grid(
    x_min=extent["x"][0],
    x_max=extent["x"][1],
    y_min=extent["y"][0],
    y_max=extent["y"][1],
    n_cells_x=20,
    n_cells_y=20,
)
hexagonal_grid_gdf.boundary.plot()
```

Example 39 (unknown):
```unknown
sdata["hexagonal_grid"] = hexagonal_grid_gdf
```

Example 40 (python):
```python
fig, axs = plt.subplots(1, 2, figsize=(8, 3))
from spatialdata_plot.pl.utils import set_zero_in_cmap_to_transparent

new_cmap = set_zero_in_cmap_to_transparent(cmap="viridis")

(
    sdata.aggregate(values="nucleus_boundaries", by="checkboard_grid", value_key="Adgre1")
    .pl.render_shapes("checkboard_grid", color="Adgre1", cmap=new_cmap)
    .pl.show(ax=axs[0])
)
sdata.pl.render_shapes("nucleus_boundaries", color="Adgre1").pl.show(ax=axs[1])
```

Example 41 (python):
```python
fig, axs = plt.subplots(1, 2, figsize=(8, 3))
from spatialdata_plot.pl.utils import set_zero_in_cmap_to_transparent

new_cmap = set_zero_in_cmap_to_transparent(cmap="viridis")

(
    sdata.aggregate(values="nucleus_boundaries", by="hexagonal_grid", value_key="Adgre1")
    .pl.render_shapes("hexagonal_grid", color="Adgre1", cmap=new_cmap)
    .pl.show(ax=axs[0])
)
sdata.pl.render_shapes("nucleus_boundaries", color="Adgre1").pl.show(ax=axs[1])
```

Example 42 (unknown):
```unknown
aggregate()
```

Example 43 (unknown):
```unknown
aggregate()
```

Example 44 (unknown):
```unknown
GeoDataFrame
```

Example 45 (unknown):
```unknown
DaskDataFrame
```

Example 46 (unknown):
```unknown
sdata["table"].var_names
```

Example 47 (unknown):
```unknown
Index(['Acta2', 'Adamtsl2', 'Adgre1', 'Adgrg6', 'Atp6v0d2', 'Axl', 'C5ar1',
       'Ccr2', 'Ccr7', 'Cd14', 'Cd19', 'Cd207', 'Cd209a', 'Cd36', 'Cd3e',
       'Cd5l', 'Cd79a', 'Cd9', 'Chil3', 'Clec10a', 'Clec4f', 'Clec9a', 'Clic5',
       'Col1a1', 'Colec11', 'Cox6a2', 'Cx3cr1', 'Cxcl12', 'Cyp2e1', 'Dcn',
       'Des', 'Dpt', 'Epcam', 'F13a1', 'Fcgr1', 'Flt3', 'Flt4', 'Fn1', 'Folr2',
       'Gdf15', 'Ghr', 'Gja5', 'Gls2', 'Glul', 'Gpnmb', 'Grip1', 'Hal', 'Hgf',
       'Igfbp3', 'Itgae', 'Itgax', 'Itgb7', 'Krt19', 'Lgr5', 'Lhx6', 'Lilra5',
       'Lpl', 'Lyve1', 'Mafb', 'Marco', 'Mfap4', 'Mgl2', 'Mmp12', 'Mmrn1',
       'Msln', 'Myh11', 'Ncam1', 'Ngfr', 'Nrxn1', 'Olfml3', 'Pck1', 'Pdgfra',
       'Pdgfrb', 'Pecam1', 'Plpp1', 'Prox1', 'Reln', 'Rspo3', 'Sds', 'Sept3',
       'Siglech', 'Sirpa', 'Slc40a1', 'Sox9', 'Spn', 'Spon2', 'Spp1', 'Stab2',
       'Svep1', 'Timd4', 'Tmem119', 'Trem2', 'Upk3b', 'Vsig4', 'Vwf', 'Wnt2',
       'Wnt9b', 'Wt1', 'Xcr1'],
      dtype='object')
```

Example 48 (unknown):
```unknown
sdata.get_annotated_regions(sdata["table"])
```

Example 49 (unknown):
```unknown
'nucleus_boundaries'
```

Example 50 (python):
```python
aggregated = sdata.aggregate(values="nucleus_boundaries", by="hexagonal_grid", value_key="Acta2")
print(aggregated["table"].var_names)
aggregated.pl.render_shapes("hexagonal_grid", color="Acta2", cmap=new_cmap).pl.show()
```

Example 51 (unknown):
```unknown
Index(['Acta2'], dtype='object')
```

Example 52 (unknown):
```unknown
sdata["table"].obs
```

Example 53 (python):
```python
aggregated = sdata.aggregate(values="nucleus_boundaries", by="hexagonal_grid", value_key="annotation")
print(aggregated["table"].var_names)
aggregated.pl.render_shapes("hexagonal_grid", color="Kupffer cells", cmap=new_cmap).pl.show()
```

Example 54 (unknown):
```unknown
Index(['B cells', 'Cholangiocytes', 'Fibroblast', 'Hepatocytes',
       'Kupffer cells', 'LSEC Central', 'LSEC Portal', 'Other immunecells',
       'stellate', 'unknown_celltype'],
      dtype='object')
```

Example 55 (unknown):
```unknown
GeoDataFrame
```

Example 56 (unknown):
```unknown
GeoDataFrame
```

Example 57 (unknown):
```unknown
sdata["nucleus_boundaries"]["area"] = sdata["nucleus_boundaries"].geometry.area
sdata["nucleus_boundaries"]
```

Example 58 (python):
```python
aggregated = sdata.aggregate(values="nucleus_boundaries", by="hexagonal_grid", value_key="area")
print(aggregated["table"].var_names)
aggregated.pl.render_shapes("hexagonal_grid", color="area", cmap=new_cmap).pl.show()
```

Example 59 (unknown):
```unknown
Index(['area'], dtype='object')
```

Example 60 (unknown):
```unknown
spatialdata.aggregate()
```

Example 61 (unknown):
```unknown
SpatialData.aggregate()
```

Example 62 (unknown):
```unknown
aggregate()
```

Example 63 (unknown):
```unknown
SpatialData
```

Example 64 (unknown):
```unknown
values_sdata
```

Example 65 (unknown):
```unknown
res0 = sdata.aggregate(values="nucleus_boundaries", by="hexagonal_grid", value_key="Acta2")
```

Example 66 (python):
```python
from spatialdata import aggregate

res1 = aggregate(
    values_sdata=sdata, by_sdata=sdata, values="nucleus_boundaries", by="hexagonal_grid", value_key="Acta2"
)
```

Example 67 (python):
```python
from spatialdata.testing import assert_spatial_data_objects_are_identical

assert_spatial_data_objects_are_identical(res0, res1)
```

Example 68 (unknown):
```unknown
SpatialElement
```

Example 69 (unknown):
```unknown
hexagonal_grid
```

Example 70 (unknown):
```unknown
aggregate()
```

Example 71 (unknown):
```unknown
SpatialElement
```

Example 72 (unknown):
```unknown
res2 = aggregate(
    values_sdata=sdata,
    values="nucleus_boundaries",
    by=sdata["hexagonal_grid"],
    value_key="Acta2",
)
res2
```

Example 73 (unknown):
```unknown
SpatialData object
├── Shapes
│     └── 'by': GeoDataFrame shape: (400, 1) (2D shapes)
└── Tables
      └── 'table': AnnData (400, 1)
with coordinate systems:
    ▸ 'global', with elements:
        by (Shapes)
```

Example 74 (python):
```python
from anndata.tests.helpers import assert_equal

assert_equal(res0["table"].X, res2["table"].X)
```

Example 75 (unknown):
```unknown
res0["table"].obs
```

Example 76 (unknown):
```unknown
res2["table"].obs
```

Example 77 (unknown):
```unknown
GeoDataFrame
```

Example 78 (unknown):
```unknown
spatialdata.aggregate()
```

Example 79 (unknown):
```unknown
SpatialData.aggregate()
```

---

## Transformations utils — spatialdata

**URL:** http://127.0.0.1:9179/en_latest_api_transformations_utils.html

**Contents:**
- Transformations utils
- Contents
- Transformations utils#

Get the transformation/s of an element.

element (DataArray | DataTree | GeoDataFrame | DataFrame) – The element.

to_coordinate_system (str | None (default: None)) – The coordinate system to which the transformation should be returned. If None and get_all=False returns the transformation from the ‘global’ coordinate system (default system). If None and get_all=True returns all transformations.

The coordinate system to which the transformation should be returned.

If None and get_all=False returns the transformation from the ‘global’ coordinate system (default system).

If None and get_all=True returns all transformations.

get_all (bool (default: False)) – If True, all transformations are returned. If True, to_coordinate_system needs to be None.

BaseTransformation | dict[str, BaseTransformation]

: The transformation, if to_coordinate_system is not None, otherwise a dictionary of transformations to all the coordinate systems.

: The transformation, if to_coordinate_system is not None, otherwise a dictionary of transformations to all the coordinate systems.

Set a transformation/s to an element, in-memory or to disk.

element (DataArray | DataTree | GeoDataFrame | DataFrame) – The element to set the transformation/s to.

transformation (BaseTransformation | dict[str, BaseTransformation]) – The transformation/s to set.

to_coordinate_system (str | None (default: None)) – The coordinate system to set the transformation/s to. If None and set_all=False sets the transformation to the ‘global’ coordinate system (default system). If None and set_all=True sets all transformations.

The coordinate system to set the transformation/s to.

If None and set_all=False sets the transformation to the ‘global’ coordinate system (default system).

If None and set_all=True sets all transformations.

set_all (bool (default: False)) – If True, all transformations are set. If False, only the transformation to the specified coordinate system is set. If True, to_coordinate_system needs to be None.

write_to_sdata (SpatialData | None (default: None)) – The SpatialData object to set the transformation/s to. If None, the transformation/s are set in-memory. If not None, the element needs to belong to the SpatialData object, and the SpatialData object needs to be backed.

Remove a transformation/s from an element, in-memory or from disk.

element (DataArray | DataTree | GeoDataFrame | DataFrame) – The element to remove the transformation/s from.

to_coordinate_system (str | None (default: None)) – The coordinate system to remove the transformation/s from. If None, all transformations are removed. If None and remove_all=False removes the transformation from the ‘global’ coordinate system(default system). If None and remove_all=True removes all transformations.

The coordinate system to remove the transformation/s from. If None, all transformations are removed.

If None and remove_all=True removes all transformations.

remove_all (bool (default: False)) – If True, all transformations are removed. If True, to_coordinate_system needs to be None.

write_to_sdata (SpatialData | None (default: None)) – The SpatialData object to remove the transformation/s from. If None, the transformation/s are removed in-memory. If not None, the element needs to belong to the SpatialData object, and the SpatialData object needs to be backed.

Get the transformation to map a coordinate system (intrinsic or extrinsic) to another one.

source_coordinate_system (DataArray | DataTree | GeoDataFrame | DataFrame | str) – The source coordinate system. Can be a SpatialElement (intrinsic coordinate system) or a string (extrinsic coordinate system).

target_coordinate_system (DataArray | DataTree | GeoDataFrame | DataFrame | str) – The target coordinate system. Can be a SpatialElement (intrinsic coordinate system) or a string (extrinsic coordinate system).

shortest_path (bool (default: True)) – Whether to return the shortest paths when multiple paths are found between the coordinate systems and a single shortest path is found. If False, an error is raised when multiple paths exist. The same error is raised if True, but multiple paths of the same shortest lenghts are found.

: The transformation to map the source coordinate system to the target coordinate system.

: The transformation to map the source coordinate system to the target coordinate system.

Get a similarity transformation between two lists of (n >= 3) landmarks.

Note that landmarks are assumed to be in the same space.

references_coords (GeoDataFrame | DataFrame) – landmarks annotating the reference element. Must be a valid element describing points or circles.

moving_coords (GeoDataFrame | DataFrame) – landmarks annotating the moving element. Must be a valid element describing points or circles.

: The Affine transformation that maps the moving element to the reference element.

: The Affine transformation that maps the moving element to the reference element.

If you save the landmark points using napari_spatialdata, they will be alredy saved as circles. Here is an example on how to call this function on two sets of numpy arrays describing x, y coordinates. >>> import numpy as np >>> from spatialdata.models import PointsModel >>> from spatialdata.transformations import get_transformation_between_landmarks >>> points_moving = np.array([[0, 0], [1, 1], [2, 2]]) >>> points_reference = np.array([[0, 0], [10, 10], [20, 20]]) >>> moving_coords = PointsModel(points_moving) >>> references_coords = PointsModel(points_reference) >>> transformation = get_transformation_between_landmarks(references_coords, moving_coords)

Maps a moving object into a reference object using two lists of (n >= 3) landmarks.

This returns the transformations that enable this mapping and optionally saves them, to map to a new shared coordinate system.

references_coords (GeoDataFrame | DataFrame) – landmarks annotating the reference element. Must be a valid element describing points or circles.

moving_coords (GeoDataFrame | DataFrame) – landmarks annotating the moving element. Must be a valid element describing points or circles.

reference_element (DataArray | DataTree | GeoDataFrame | DataFrame) – the reference element.

moving_element (DataArray | DataTree | GeoDataFrame | DataFrame) – the moving element.

reference_coordinate_system (str (default: 'global')) – the coordinate system of the reference element that have been used to annotate the landmarks.

moving_coordinate_system (str (default: 'global')) – the coordinate system of the moving element that have been used to annotate the landmarks.

new_coordinate_system (str | None (default: None)) – If provided, both elements will be mapped to this new coordinate system with the new transformations just computed.

write_to_sdata (SpatialData | None (default: None)) – If provided, the transformations will be saved to disk in the specified SpatialData object. The SpatialData object must be backed and must contain both the reference and moving elements.

: A similarity transformation that maps the moving element to the same coordinate of reference element in the coordinate system specified by reference_coordinate_system.

: A similarity transformation that maps the moving element to the same coordinate of reference element in the coordinate system specified by reference_coordinate_system.

Remove (inplace) all transformations to a specific coordinate system from all the elements of a SpatialData object.

sdata (SpatialData) – The SpatialData object.

coordinate_system (str) – The coordinate system to remove the transformations from.

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
SpatialData
```

Example 2 (unknown):
```unknown
get_transformation()
```

Example 3 (unknown):
```unknown
set_transformation()
```

Example 4 (unknown):
```unknown
remove_transformation()
```

Example 5 (unknown):
```unknown
get_transformation_between_coordinate_systems()
```

Example 6 (unknown):
```unknown
get_transformation_between_landmarks()
```

Example 7 (unknown):
```unknown
align_elements_using_landmarks()
```

Example 8 (unknown):
```unknown
remove_transformations_to_coordinate_system()
```

Example 9 (unknown):
```unknown
GeoDataFrame
```

Example 10 (unknown):
```unknown
get_all=False
```

Example 11 (unknown):
```unknown
get_all=True
```

Example 12 (unknown):
```unknown
to_coordinate_system
```

Example 13 (unknown):
```unknown
BaseTransformation
```

Example 14 (unknown):
```unknown
BaseTransformation
```

Example 15 (unknown):
```unknown
to_coordinate_system
```

Example 16 (unknown):
```unknown
GeoDataFrame
```

Example 17 (unknown):
```unknown
BaseTransformation
```

Example 18 (unknown):
```unknown
BaseTransformation
```

Example 19 (unknown):
```unknown
set_all=False
```

Example 20 (unknown):
```unknown
set_all=True
```

Example 21 (unknown):
```unknown
to_coordinate_system
```

Example 22 (unknown):
```unknown
SpatialData
```

Example 23 (unknown):
```unknown
GeoDataFrame
```

Example 24 (unknown):
```unknown
remove_all=False
```

Example 25 (unknown):
```unknown
remove_all=True
```

Example 26 (unknown):
```unknown
to_coordinate_system
```

Example 27 (unknown):
```unknown
SpatialData
```

Example 28 (unknown):
```unknown
GeoDataFrame
```

Example 29 (unknown):
```unknown
GeoDataFrame
```

Example 30 (unknown):
```unknown
BaseTransformation
```

Example 31 (unknown):
```unknown
GeoDataFrame
```

Example 32 (unknown):
```unknown
GeoDataFrame
```

Example 33 (unknown):
```unknown
GeoDataFrame
```

Example 34 (unknown):
```unknown
GeoDataFrame
```

Example 35 (unknown):
```unknown
GeoDataFrame
```

Example 36 (unknown):
```unknown
GeoDataFrame
```

Example 37 (unknown):
```unknown
SpatialData
```

Example 38 (unknown):
```unknown
BaseTransformation
```

Example 39 (unknown):
```unknown
SpatialData
```

Example 40 (unknown):
```unknown
get_transformation()
```

Example 41 (unknown):
```unknown
set_transformation()
```

Example 42 (unknown):
```unknown
remove_transformation()
```

Example 43 (unknown):
```unknown
get_transformation_between_coordinate_systems()
```

Example 44 (unknown):
```unknown
get_transformation_between_landmarks()
```

Example 45 (unknown):
```unknown
align_elements_using_landmarks()
```

Example 46 (unknown):
```unknown
remove_transformations_to_coordinate_system()
```

---

## I. Use SpatialData with your data: the SpatialData object. — spatialdata

**URL:** http://127.0.0.1:9179/en_latest_tutorials_notebooks_notebooks_examples_models1.html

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
- Reader functions from spatialdata-io#
- Construct a SpatialData object from scratch.#
  - The SpatialData class#
  - Extending existing objects with the incremental IO APIs#
    - Associated Zarr store#
    - Removing elements#
    - Adding elements#
    - Modifying the metadata#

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
SpatialData
```

Example 4 (unknown):
```unknown
SpatialData
```

Example 5 (unknown):
```unknown
spatialdata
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
spatialdata-io
```

Example 9 (unknown):
```unknown
SpatialData
```

Example 10 (unknown):
```unknown
spatialdata
```

Example 11 (unknown):
```unknown
SpatialData
```

Example 12 (unknown):
```unknown
spatialdata
```

Example 13 (unknown):
```unknown
spatialdata
```

Example 14 (unknown):
```unknown
spatialdata
```

Example 15 (unknown):
```unknown
feature_slice.zarr
```

Example 16 (unknown):
```unknown
spatialdata
```

Example 17 (python):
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

Example 18 (python):
```python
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

Example 19 (unknown):
```unknown
spatialdata-io
```

Example 20 (unknown):
```unknown
spatialdata-io
```

Example 21 (python):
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

Example 22 (unknown):
```unknown
visium_hd()
```

Example 23 (unknown):
```unknown
sdata = visium_hd(
    path_read,
    load_all_images=True,
    fullres_image_file="Visium_HD_Mouse_Small_Intestine_tissue_image.btf",
)
```

Example 24 (unknown):
```unknown
spatialdata-io
```

Example 25 (unknown):
```unknown
spatialdata-io
```

Example 26 (unknown):
```unknown
napari-spatialdata
```

Example 27 (unknown):
```unknown
SpatialData
```

Example 28 (unknown):
```unknown
spatialdata-io
```

Example 29 (unknown):
```unknown
SpatialData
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
SpatialData
```

Example 33 (unknown):
```unknown
SpatialData
```

Example 34 (unknown):
```unknown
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

Example 35 (unknown):
```unknown
my_images = {"you": sdata["blobs_image"]}
my_labels = {"can": sdata["blobs_labels"], "use": sdata["blobs_multiscale_labels"]}
my_points = {"any": sdata["blobs_points"], "unique": sdata["blobs_points"]}
my_shapes = {"name": sdata["blobs_circles"]}
my_tables = {"here": sdata["table"]}
```

Example 36 (unknown):
```unknown
SpatialData
```

Example 37 (unknown):
```unknown
# empty object
SpatialData()
```

Example 38 (unknown):
```unknown
SpatialData object
with coordinate systems:
```

Example 39 (unknown):
```unknown
# just points
SpatialData(points=my_points)
```

Example 40 (unknown):
```unknown
SpatialData object
└── Points
      ├── 'any': DataFrame with shape: (<Delayed>, 4) (2D points)
      └── 'unique': DataFrame with shape: (<Delayed>, 4) (2D points)
with coordinate systems:
    ▸ 'global', with elements:
        any (Points), unique (Points)
```

Example 41 (unknown):
```unknown
# full object
SpatialData(images=my_images, labels=my_labels, points=my_points, shapes=my_shapes, tables=my_tables)
```

Example 42 (unknown):
```unknown
SpatialData object
├── Images
│     └── 'you': DataArray[cyx] (3, 512, 512)
├── Labels
│     ├── 'can': DataArray[yx] (512, 512)
│     └── 'use': DataTree[yx] (512, 512), (256, 256), (128, 128)
├── Points
│     ├── 'any': DataFrame with shape: (<Delayed>, 4) (2D points)
│     └── 'unique': DataFrame with shape: (<Delayed>, 4) (2D points)
├── Shapes
│     └── 'name': GeoDataFrame shape: (5, 2) (2D shapes)
└── Tables
      └── 'here': AnnData (26, 3)
with coordinate systems:
    ▸ 'global', with elements:
        you (Images), can (Labels), use (Labels), any (Points), unique (Points), name (Shapes)
```

Example 43 (python):
```python
merged_dict = my_images | my_labels | my_points | my_shapes | my_tables
print(merged_dict.keys())

sdata = SpatialData.from_elements_dict(merged_dict)
print(sdata)
```

Example 44 (unknown):
```unknown
dict_keys(['you', 'can', 'use', 'any', 'unique', 'name', 'here'])
SpatialData object
├── Images
│     └── 'you': DataArray[cyx] (3, 512, 512)
├── Labels
│     ├── 'can': DataArray[yx] (512, 512)
│     └── 'use': DataTree[yx] (512, 512), (256, 256), (128, 128)
├── Points
│     ├── 'any': DataFrame with shape: (<Delayed>, 4) (2D points)
│     └── 'unique': DataFrame with shape: (<Delayed>, 4) (2D points)
├── Shapes
│     └── 'name': GeoDataFrame shape: (5, 2) (2D shapes)
└── Tables
      └── 'here': AnnData (26, 3)
with coordinate systems:
    ▸ 'global', with elements:
        you (Images), can (Labels), use (Labels), any (Points), unique (Points), name (Shapes)
```

Example 45 (python):
```python
# shapes before
print(list(sdata.shapes.keys()))

# let's add a shallow copy
element = sdata["name"]
sdata["another_shape"] = element
print(list(sdata.shapes.keys()))

# let's add a deep copy (we provide APIs for deepcopying elements)
from spatialdata import deepcopy

element2 = deepcopy(sdata["name"])
sdata["yet_another_shape"] = element2
print(list(sdata.shapes.keys()))
```

Example 46 (unknown):
```unknown
['name']
['name', 'another_shape']
['name', 'another_shape', 'yet_another_shape']
```

Example 47 (python):
```python
# if you use unique names here, it will overwrite the previous one (as long as the element is of the same element type)
sdata["name"] = element

import pytest

with pytest.raises(KeyError, match="'Key `name` is not unique, or another case-variant of it exists."):
    sdata.images["name"] = sdata["you"]
```

Example 48 (unknown):
```unknown
del sdata["can"]
```

Example 49 (unknown):
```unknown
assert "can" not in sdata
```

Example 50 (unknown):
```unknown
sdata = sdata.subset(["you", "yet_another_shape"])
sdata
```

Example 51 (unknown):
```unknown
SpatialData object
├── Images
│     └── 'you': DataArray[cyx] (3, 512, 512)
└── Shapes
      └── 'yet_another_shape': GeoDataFrame shape: (5, 2) (2D shapes)
with coordinate systems:
    ▸ 'global', with elements:
        you (Images), yet_another_shape (Shapes)
```

Example 52 (unknown):
```unknown
SpatialData
```

Example 53 (python):
```python
f = Path(tmpdir) / "data.zarr"
sdata.write(f, overwrite=True)
read_again = read_zarr(f)
print(read_again)
```

Example 54 (python):
```python
INFO     The Zarr backing store has been changed from None the new file path: /tmp/tmpprm0huw3/data.zarr           
SpatialData object, with associated Zarr store: /private/tmp/tmpprm0huw3/data.zarr
├── Images
│     └── 'you': DataArray[cyx] (3, 512, 512)
└── Shapes
      └── 'yet_another_shape': GeoDataFrame shape: (5, 2) (2D shapes)
with coordinate systems:
    ▸ 'global', with elements:
        you (Images), yet_another_shape (Shapes)
```

Example 55 (unknown):
```unknown
sdata['name'] = element
```

Example 56 (unknown):
```unknown
SpatialData
```

Example 57 (unknown):
```unknown
SpatialData().path is None
```

Example 58 (unknown):
```unknown
# sdata has been previously written to disk
sdata.path
```

Example 59 (unknown):
```unknown
PosixPath('/tmp/tmpprm0huw3/data.zarr')
```

Example 60 (python):
```python
# read_again has been previously read from disk
read_again.path
```

Example 61 (unknown):
```unknown
PosixPath('/tmp/tmpprm0huw3/data.zarr')
```

Example 62 (unknown):
```unknown
sdata.delete_element_from_disk("yet_another_shape")
```

Example 63 (unknown):
```unknown
sdata["yet_another_shape"]
```

Example 64 (unknown):
```unknown
sdata.elements_paths_on_disk()
```

Example 65 (unknown):
```unknown
['images/you']
```

Example 66 (unknown):
```unknown
del sdata["yet_another_shape"]
```

Example 67 (unknown):
```unknown
new_image = sdata["you"]
sdata["new_image"] = new_image
sdata.write_element("new_image")
```

Example 68 (unknown):
```unknown
sdata.elements_paths_on_disk()
```

Example 69 (unknown):
```unknown
['images/new_image', 'images/you']
```

Example 70 (unknown):
```unknown
SpatialData
```

Example 71 (unknown):
```unknown
write_transformations()
```

Example 72 (python):
```python
write_metadata()
```

Example 73 (python):
```python
write_consolidated_metadata()
```

Example 74 (unknown):
```unknown
spatialdata-io
```

Example 75 (unknown):
```unknown
SpatialData
```

Example 76 (unknown):
```unknown
SpatialData
```

---

## Testing utilities — spatialdata

**URL:** http://127.0.0.1:9179/en_latest_api_testing.html

**Contents:**
- Testing utilities
- Contents
- Testing utilities#

Compare two SpatialData objects and assert that they are identical.

sdata0 (SpatialData) – The first SpatialData object.

sdata1 (SpatialData) – The second SpatialData object.

check_transformations (bool (default: True)) – Whether to check if the transformations are identical, for each element.

check_metadata (bool (default: True)) – Whether to check if the metadata is identical, for each element.

AssertionError – If the two SpatialData objects are not identical.

If check_metadata is True but check_transformations is False, the metadata will be compared with the exclusion of the transformations.

With the current implementation, the transformations Translate([1.0, 2.0], axes=(‘x’, ‘y’)) and Translate([2.0, 1.0], axes=(‘y’, ‘x’)) are considered different. A quick way to avoid an error in this case is to use the check_transformations=False parameter.

Compare two elements (two SpatialElements or two tables) and assert that they are identical.

element0 (DataArray | DataTree | GeoDataFrame | DataFrame | AnnData) – The first element.

element1 (DataArray | DataTree | GeoDataFrame | DataFrame | AnnData) – The second element.

check_transformations (bool (default: True)) – Whether to check if the transformations of the elements are identical.

check_metadata (bool (default: True)) – Whether to check if the metadata of the elements is identical.

AssertionError – If the two elements are not identical.

Please see spatialdata.testing.assert_spatial_data_objects_are_identical() for additional comments.

Compare two dictionaries of elements and assert that they are identical (except for the order of the keys).

The dictionaries of elements can be obtained from a SpatialData object using the .shapes, .labels, .points, .images and .tables properties.

elements0 (Images | Labels | Shapes | Points | Tables) – The first dictionary of elements.

elements1 (Images | Labels | Shapes | Points | Tables) – The second dictionary of elements.

check_transformations (bool (default: True)) – Whether to check if the transformations are identical, for each element.

check_metadata (bool (default: True)) – Whether to check if the metadata is identical, for each element.

AssertionError – If the two dictionaries of elements are not identical.

Please see spatialdata.testing.assert_spatial_data_objects_are_identical() for additional comments.

Data formats (advanced)

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
SpatialData
```

Example 2 (unknown):
```unknown
assert_spatial_data_objects_are_identical()
```

Example 3 (unknown):
```unknown
assert_elements_are_identical()
```

Example 4 (unknown):
```unknown
assert_elements_dict_are_identical()
```

Example 5 (unknown):
```unknown
SpatialData
```

Example 6 (unknown):
```unknown
SpatialData
```

Example 7 (python):
```python
check_metadata
```

Example 8 (unknown):
```unknown
check_transformations
```

Example 9 (unknown):
```unknown
GeoDataFrame
```

Example 10 (unknown):
```unknown
GeoDataFrame
```

Example 11 (unknown):
```unknown
spatialdata.testing.assert_spatial_data_objects_are_identical()
```

Example 12 (unknown):
```unknown
spatialdata.testing.assert_spatial_data_objects_are_identical()
```

Example 13 (unknown):
```unknown
assert_spatial_data_objects_are_identical()
```

Example 14 (unknown):
```unknown
assert_elements_are_identical()
```

Example 15 (unknown):
```unknown
assert_elements_dict_are_identical()
```

---

## Datasets — spatialdata

**URL:** http://127.0.0.1:9179/en_latest_api_datasets.html

**Contents:**
- Datasets
- Contents
- Datasets#

Convenience small datasets

length (int (default: 512)) – Length of the image/labels.

n_points (int (default: 200)) – Number of points to generate.

n_shapes (int (default: 5)) – Number of max shapes to generate. At most, as if overlapping they will be discarded

extra_coord_system (str | None (default: None)) – Extra coordinate space on top of the standard global coordinate space. Will have only identity transform.

n_channels (int (default: 3)) – Number of channels of the image

: SpatialData object with blobs dataset.

: SpatialData object with blobs dataset.

Return the blobs dataset with the desired element annotated by the table.

name (Literal['blobs_labels', 'blobs_multiscale_labels', 'blobs_circles', 'blobs_polygons', 'blobs_multipolygons']) – Name of the element to annotate. One of “blobs_labels”, “blobs_multiscale_labels”, “blobs_circles”, “blobs_polygons”, “blobs_multipolygons”.

: SpatialData object with the desired element annotated by the table.

: SpatialData object with the desired element annotated by the table.

Transformations utils

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
SpatialData
```

Example 2 (unknown):
```unknown
blobs_annotating_element()
```

Example 3 (unknown):
```unknown
SpatialData
```

Example 4 (unknown):
```unknown
'blobs_labels'
```

Example 5 (unknown):
```unknown
'blobs_multiscale_labels'
```

Example 6 (unknown):
```unknown
'blobs_circles'
```

Example 7 (unknown):
```unknown
'blobs_polygons'
```

Example 8 (unknown):
```unknown
'blobs_multipolygons'
```

Example 9 (unknown):
```unknown
SpatialData
```

Example 10 (unknown):
```unknown
SpatialData
```

Example 11 (unknown):
```unknown
blobs_annotating_element()
```

---

## Technology focus: Visium HD — spatialdata

**URL:** http://127.0.0.1:9179/en/stable/tutorials/notebooks/notebooks/examples/technology_visium_hd.html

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
  - Plotting the vector geometries#
  - Performant on-the-fly data rasterization#
  - Plotting subsets of the data#
- Plotting clusters#
- Interactive visualization with napari#
  - Vector-based visualization#
  - Raster-based visualization#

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
spatialdata
```

Example 5 (unknown):
```unknown
rasterize_bins()
```

Example 6 (unknown):
```unknown
rasterize_bins()
```

Example 7 (unknown):
```unknown
%load_ext jupyter_black
%load_ext autoreload
%autoreload 2
```

Example 8 (unknown):
```unknown
spatialdata-io
```

Example 9 (unknown):
```unknown
visium_hd.zarr
```

Example 10 (unknown):
```unknown
visium_hd_zarr_path = "./visium_hd.zarr"
```

Example 11 (python):
```python
%%time
import spatialdata as sd
import spatialdata_plot  # noqa: F401

sdata = sd.read_zarr(visium_hd_zarr_path)
sdata
```

Example 12 (python):
```python
# let's make the var names unique; this improves performance in accessing the tabular data and is necessary to be able to plot the data
for table in sdata.tables.values():
    table.var_names_make_unique()
```

Example 13 (python):
```python
import matplotlib.pyplot as plt

axes = plt.subplots(1, 2, figsize=(10, 5))[1].flatten()
sdata.pl.render_images("Visium_HD_Mouse_Small_Intestine_full_image").pl.show(ax=axes[0], title="Full image")
sdata.pl.render_images("Visium_HD_Mouse_Small_Intestine_cytassist_image").pl.show(ax=axes[1], title="CytAssit image")
```

Example 14 (unknown):
```unknown
spatialdata.get_extent()
```

Example 15 (unknown):
```unknown
spatialdata
```

Example 16 (unknown):
```unknown
ax.set_xlim()
```

Example 17 (python):
```python
from spatialdata import get_extent

data_extent = get_extent(
    sdata["Visium_HD_Mouse_Small_Intestine_full_image"], coordinate_system="Visium_HD_Mouse_Small_Intestine"
)
data_extent
```

Example 18 (python):
```python
from spatialdata import bounding_box_query

queried_cytassist = bounding_box_query(
    sdata["Visium_HD_Mouse_Small_Intestine_cytassist_image"],
    min_coordinate=[data_extent["x"][0], data_extent["y"][0]],
    max_coordinate=[data_extent["x"][1], data_extent["y"][1]],
    axes=("x", "y"),
    target_coordinate_system="Visium_HD_Mouse_Small_Intestine",
)
sdata["queried_cytassist"] = queried_cytassist
```

Example 19 (python):
```python
axes = plt.subplots(1, 2, figsize=(10, 5))[1].flatten()
sdata.pl.render_images("Visium_HD_Mouse_Small_Intestine_full_image").pl.show(ax=axes[0], title="Full image")
sdata.pl.render_images("queried_cytassist").pl.show(ax=axes[1], title="CytAssit image")
```

Example 20 (unknown):
```unknown
SpatialData
```

Example 21 (python):
```python
axes = plt.subplots(1, 2, figsize=(10, 5))[1].flatten()


def crop0(x):
    return bounding_box_query(
        x,
        min_coordinate=[5000, 8000],
        max_coordinate=[10000, 13000],
        axes=("x", "y"),
        target_coordinate_system="Visium_HD_Mouse_Small_Intestine",
    )


crop0(sdata).pl.render_images("Visium_HD_Mouse_Small_Intestine_full_image").pl.show(
    ax=axes[0], title="Full image", coordinate_systems="Visium_HD_Mouse_Small_Intestine"
)
crop0(sdata).pl.render_images("queried_cytassist").pl.show(
    ax=axes[1], title="CytAssit image", coordinate_systems="Visium_HD_Mouse_Small_Intestine"
)
```

Example 22 (unknown):
```unknown
rasterize_bins()
```

Example 23 (python):
```python
%%time
plt.figure(figsize=(10, 10))
ax = plt.gca()

gene_name = "AA986860"
sdata.pl.render_shapes("Visium_HD_Mouse_Small_Intestine_square_016um", color=gene_name, method="datashader").pl.show(
    coordinate_systems="Visium_HD_Mouse_Small_Intestine", ax=ax
)
```

Example 24 (unknown):
```unknown
rasterize_bins()
```

Example 25 (python):
```python
%%time
from spatialdata import rasterize_bins

for bin_size in ["016", "008", "002"]:
    # rasterize_bins() requires a compresed sparse column (csc) matrix
    sdata.tables[f"square_{bin_size}um"].X = sdata.tables[f"square_{bin_size}um"].X.tocsc()
    rasterized = rasterize_bins(
        sdata,
        f"Visium_HD_Mouse_Small_Intestine_square_{bin_size}um",
        f"square_{bin_size}um",
        "array_col",
        "array_row",
    )
    sdata[f"rasterized_{bin_size}um"] = rasterized
```

Example 26 (unknown):
```unknown
%%time
# this is very fast
sdata["rasterized_002um"].sel(c=gene_name).compute()
# this must not be called
# sdata["rasterized_002um"].compute()
```

Example 27 (unknown):
```unknown
scale="full"
```

Example 28 (unknown):
```unknown
spatialdata-plot
```

Example 29 (python):
```python
%%time
plt.figure(figsize=(10, 10))
ax = plt.gca()

sdata.pl.render_images("rasterized_016um", channel=gene_name, scale="full").pl.show(
    coordinate_systems="Visium_HD_Mouse_Small_Intestine", ax=ax
)
```

Example 30 (python):
```python
%%time

from spatialdata_plot.pl.utils import set_zero_in_cmap_to_transparent

for change_limits in [False, True]:
    plt.figure(figsize=(10, 10))
    ax = plt.gca()
    sdata.pl.render_images("rasterized_002um", channel=gene_name, scale="full").pl.show(
        coordinate_systems="Visium_HD_Mouse_Small_Intestine", ax=ax
    )
    sdata["rasterized_002um"]
    if change_limits:
        plt.xlim([14000, 15000])
        plt.ylim([14000, 15000])
plt.show()
```

Example 31 (python):
```python
from matplotlib.colors import ListedColormap

# define the colors for the colormap (black for zeros, white for > 0)
colors = ["#000000", "#ffffff"]  # Black, White
cmap = ListedColormap(colors)

plt.figure(figsize=(10, 10))

# bug: interpolation artifact, everything is black with a few sporadic white points: https://github.com/scverse/spatialdata-plot/issues/351
# ax = plt.gca()
# let's set a small vmax value so that the color is white also after interpolation
# sdata.pl.render_images("rasterized_002um", channel=gene_name, scale="full", vmin=0, vmax=0.01, cmap=cmap).pl.show(
# coordinate_systems="global", ax=ax
# )

# workaround
plt.imshow(sdata["rasterized_002um"].sel(c=gene_name).data.compute(), cmap=cmap, vmin=0, vmax=0.01)
plt.colorbar()

plt.show()
```

Example 32 (unknown):
```unknown
rasterize_bins()
```

Example 33 (unknown):
```unknown
sdata_small = sdata.query.bounding_box(
    min_coordinate=[7000, 11000],
    max_coordinate=[10000, 14000],
    axes=("x", "y"),
    target_coordinate_system="Visium_HD_Mouse_Small_Intestine",
)
```

Example 34 (unknown):
```unknown
gene_name = "AA986860"
sdata_small.pl.render_shapes("Visium_HD_Mouse_Small_Intestine_square_016um", color=gene_name).pl.show(
    coordinate_systems="Visium_HD_Mouse_Small_Intestine"
)
```

Example 35 (unknown):
```unknown
gene_name = "AA986860"
sdata_small.pl.render_shapes(
    "Visium_HD_Mouse_Small_Intestine_square_016um", color=gene_name, method="datashader"
).pl.show(coordinate_systems="Visium_HD_Mouse_Small_Intestine")
```

Example 36 (unknown):
```unknown
gene_name = "AA986860"

for bin_size in [16, 8, 2]:
    sdata_small.pl.render_shapes(
        f"Visium_HD_Mouse_Small_Intestine_square_{bin_size:03}um",
        color=gene_name,
        method="datashader",
    ).pl.show(coordinate_systems="Visium_HD_Mouse_Small_Intestine", title=f"bin_size={bin_size}µm", figsize=(10, 10))
```

Example 37 (unknown):
```unknown
# let's display the areas where no expression is detected as transparent
new_cmap = set_zero_in_cmap_to_transparent(cmap="viridis")
new_cmap
```

Example 38 (unknown):
```unknown
gene_name = "AA986860"

for bin_size in [16, 8]:
    sdata_small.pl.render_images("Visium_HD_Mouse_Small_Intestine_full_image").pl.render_shapes(
        f"Visium_HD_Mouse_Small_Intestine_square_{bin_size:03}um", color=gene_name, cmap=new_cmap
    ).pl.show(coordinate_systems="Visium_HD_Mouse_Small_Intestine", title=f"bin_size={bin_size}µm", figsize=(10, 10))
```

Example 39 (unknown):
```unknown
sdata_small
```

Example 40 (python):
```python
method='matplotlib'
```

Example 41 (python):
```python
def crop1(x):
    return bounding_box_query(
        x,
        min_coordinate=[9000, 11000],
        max_coordinate=[10000, 12000],
        axes=("x", "y"),
        target_coordinate_system="Visium_HD_Mouse_Small_Intestine",
    )


crop1(sdata_small).pl.render_images("Visium_HD_Mouse_Small_Intestine_full_image").pl.render_shapes(
    "Visium_HD_Mouse_Small_Intestine_square_002um", color=gene_name, cmap=new_cmap, method="matplotlib"
).pl.show(coordinate_systems="Visium_HD_Mouse_Small_Intestine", title="bin_size=2µm", figsize=(10, 10))
```

Example 42 (unknown):
```unknown
gene_expression_graphclust
```

Example 43 (python):
```python
import os
from tempfile import TemporaryDirectory

import pandas as pd
import requests

# For convenience we rehost the single file containing the clusters we are interested in.
# Let's download it in a temporary directory and read it in a pandas DataFrame. The file is 2 MB.
clusters_file_url = "https://s3.embl.de/spatialdata/misc/visium_hd_mouse_intestine_16um_graphclust.csv"

with TemporaryDirectory() as tmpdir:
    path = os.path.join(tmpdir, "data.csv")
    response = requests.get(clusters_file_url)
    with open(path, "wb") as f:
        f.write(response.content)
    df = pd.read_csv(path)
```

Example 44 (python):
```python
# let's convert the Cluster dtype from int64 to categorical since later we want the plots to use a categorical colormap
df["Cluster"] = df["Cluster"].astype("category")
df.set_index("Barcode", inplace=True)
```

Example 45 (unknown):
```unknown
sdata["square_016um"].obs.head(3)
```

Example 46 (unknown):
```unknown
sdata["square_016um"].obs["Cluster"] = df["Cluster"]
```

Example 47 (unknown):
```unknown
%%time
crop0(sdata).pl.render_images("Visium_HD_Mouse_Small_Intestine_full_image").pl.render_shapes(
    "Visium_HD_Mouse_Small_Intestine_square_016um", color="Cluster"
).pl.show(coordinate_systems="Visium_HD_Mouse_Small_Intestine", title="bin_size=016µm", figsize=(10, 10))
```

Example 48 (unknown):
```unknown
napari-spatialdata
```

Example 49 (unknown):
```unknown
to_circles()
```

Example 50 (unknown):
```unknown
get_centroids()
```

Example 51 (unknown):
```unknown
rasterized_002um
```

Example 52 (unknown):
```unknown
rasterized_008um
```

Example 53 (unknown):
```unknown
rasterized_002um
```

Example 54 (unknown):
```unknown
rasterize_bins()
```

Example 55 (unknown):
```unknown
rasterize_bins()
```

Example 56 (unknown):
```unknown
napari-spatialdata
```

Example 57 (python):
```python
# the 'rasterize_002um' image, and the `new_cmap` variable have been created ealier in the notebook
# below we open napari in headless-mode and preload a layer, then we programmatically set a custom colormap

from napari.utils.colormaps import Colormap
from napari_spatialdata import Interactive

napari_cmap = Colormap(new_cmap.colors, "viridis_zero_transparent")

interactive = Interactive(sdata, headless=True)
interactive.add_element(f"rasterized_002um", "global", view_element_system=True)
interactive.get_layer(f"rasterized_002um").colormap = napari_cmap
interactive.run()
```

---

## Operations — spatialdata

**URL:** http://127.0.0.1:9179/en_latest_api_operations.html

**Contents:**
- Operations
- Contents
- Operations#

Operations on SpatialData objects.

Query a SpatialData object or SpatialElement within a bounding box.

This function can also be accessed as a method of a SpatialData object, via sdata.query.bounding_box(...), without specifying element.

element (DataArray | DataTree | GeoDataFrame | DataFrame | SpatialData) – The SpatialElement or SpatialData object to query.

axes (tuple[str, ...]) – The axes min_coordinate and max_coordinate refer to.

min_coordinate (list[int | float] | ndarray[tuple[Any, ...], dtype[floating[Any]]]) – The upper left hand corners of the bounding boxes (i.e., minimum coordinates along all dimensions). Shape: (n_boxes, n_axes) or (n_axes,) for a single box.

max_coordinate (list[int | float] | ndarray[tuple[Any, ...], dtype[floating[Any]]]) – The lower right hand corners of the bounding boxes (i.e., the maximum coordinates along all dimensions). Shape: (n_boxes, n_axes)

target_coordinate_system (str) – The coordinate system the bounding box is defined in.

filter_table (bool (default: True)) – If True, the table is filtered to only contain rows that are annotating regions contained within the bounding box.

return_request_only (bool (default: False)) – If True, the function returns the bounding box coordinates in the target coordinate system. Only valid with DataArray and DataTree elements.

DataArray | DataTree | GeoDataFrame | DataFrame | SpatialData | None

: The SpatialData object or SpatialElement containing the requested data. Eventual empty Elements are omitted by the SpatialData object.

: The SpatialData object or SpatialElement containing the requested data. Eventual empty Elements are omitted by the SpatialData object.

If the object has points element, depending on the number of points, it MAY suffer from performance issues. Please consider filtering the object before calling this function by calling the subset() method of SpatialData.

Query a SpatialData object or a SpatialElement by a polygon or multipolygon.

This function can also be accessed as a method of a SpatialData object, via sdata.query.polygon(...), without specifying element.

element (DataArray | DataTree | GeoDataFrame | DataFrame | SpatialData) – The SpatialElement or SpatialData object to query.

polygon (Polygon | MultiPolygon) – The polygon/multipolygon to query by.

target_coordinate_system (str) – The coordinate system of the polygon/multipolygon.

filter_table (bool (default: True)) – Specifies whether to filter the tables to only include tables that annotate elements in the retrieved SpatialData object of the query.

clip (bool (default: False)) – If True, the shapes are clipped to the polygon. This behavior is implemented only when querying polygons/multipolygons or circles, and it is ignored for other types of elements (images, labels, points). Importantly, when clipping is enabled, the circles will be converted to polygons before the clipping. This may affect downstream operations that rely on the circle radius or on performance, so it is recommended to disable clipping when querying circles or when querying a SpatialData object that contains circles.

DataArray | DataTree | GeoDataFrame | DataFrame | SpatialData | None

: The queried SpatialData object or SpatialElement containing the requested data. Eventual empty Elements are omitted by the SpatialData object.

: The queried SpatialData object or SpatialElement containing the requested data. Eventual empty Elements are omitted by the SpatialData object.

Here is an example for multipolygon use case. If you have a sequence of polygons/multipolygons, in particular a GeoDataFrame, and you want to query the data that belongs to any one of these shapes, you can call this function to the multipolygon obtained by merging all the polygons. To merge you can use a unary union.

Get the values from the element, from any location: df columns, obs or var columns (table).

value_key (str | list[str]) – Name of the column/channel name to get the values from

element (DataArray | DataTree | GeoDataFrame | DataFrame | AnnData | None (default: None)) – SpatialElement object or AnnData table; either element or (sdata, element_name) must be provided

sdata (SpatialData | None (default: None)) – SpatialData object; either element or (sdata, element_name) must be provided

element_name (str | None (default: None)) – Name of the element; either element or (sdata, element_name) must be provided. In case of element being an AnnData table, element_name can also be provided to subset the AnnData table to only include those rows annotating the element_name.

table_name (str | None (default: None)) – Name of the table to get the values from.

table_layer (str | None (default: None)) – Layer of the table to get the values from. If None, the values are taken from X.

return_obsm_as_is (bool (default: False)) – In case the value is in obsm the value of the key can be returned as is if return_obsm_as_is is True, otherwise creates a dataframe and returns it.

DataFrame | ndarray[tuple[Any, ...], dtype[floating[Any]]]

: DataFrame with the values requested.

: DataFrame with the values requested.

The index of the returned dataframe is the instance_key of the table for the specified element.

If the element is a labels, the eventual background (0) is not included in the dataframe of returned values.

Get the instances (index values) of the SpatialElement.

element (DataArray | DataTree | GeoDataFrame | DataFrame) – The SpatialElement.

return_background (bool (default: False)) – If True, the background label (0) is included in the output.

: pd.Series with the instances (index values) of the SpatialElement.

: pd.Series with the instances (index values) of the SpatialElement.

Get the extent (bounding box) of a SpatialData object or a SpatialElement.

e (SpatialData | DataArray | DataTree | GeoDataFrame | DataFrame) – The SpatialData object or SpatialElement to compute the extent of.

dict[str, tuple[float, float]]

: The bounding box description. min_coordinateThe minimum coordinate of the bounding box. max_coordinateThe maximum coordinate of the bounding box. axesThe names of the dimensions of the bounding box. exactWhether the extent is computed exactly or not. If True, the extent is computed exactly. If False, an approximation faster to compute is given. The approximation is guaranteed to contain all the data, see notes for details. has_imagesIf True, images are included in the computation of the extent. has_labelsIf True, labels are included in the computation of the extent. has_pointsIf True, points are included in the computation of the extent. has_shapesIf True, shapes are included in the computation of the extent. elementsIf not None, only the elements with the given names are included in the computation of the extent.

: The bounding box description.

The minimum coordinate of the bounding box.

The maximum coordinate of the bounding box.

The names of the dimensions of the bounding box.

Whether the extent is computed exactly or not.

If True, the extent is computed exactly.

If False, an approximation faster to compute is given.

The approximation is guaranteed to contain all the data, see notes for details.

If True, images are included in the computation of the extent.

If True, labels are included in the computation of the extent.

If True, points are included in the computation of the extent.

If True, shapes are included in the computation of the extent.

If not None, only the elements with the given names are included in the computation of the extent.

The extent of a SpatialData object is the extent of the union of the extents of all its elements. The extent of a SpatialElement is the extent of the element in the coordinate system specified by the argument coordinate_system.

If exact is False, first the extent of the SpatialElement before any transformation is computed. Then, the extent is transformed to the target coordinate system. This is faster than computing the extent after the transformation, since the transformation is applied to extent of the untransformed data, as opposed to transforming the data and then computing the extent.

The exact and approximate extent are the same if the transformation does not contain any rotation or shear, or in the case in which the transformation is affine but all the corners of the extent of the untransformed data (bounding box corners) are part of the dataset itself. Note that this is always the case for raster data.

An extreme case is a dataset composed of the two points (0, 0) and (1, 1), rotated anticlockwise by 45 degrees. The exact extent is the bounding box [minx, miny, maxx, maxy] = [0, 0, 0, 1.414], while the approximate extent is the box [minx, miny, maxx, maxy] = [-0.707, 0, 0.707, 1.414].

Get the centroids of the geometries contained in a SpatialElement, as a new Points element.

e (DataArray | DataTree | GeoDataFrame | DataFrame) – The SpatialElement. Only points, shapes (circles, polygons and multipolygons) and labels are supported.

coordinate_system (str (default: 'global')) – The coordinate system in which the centroids are computed.

return_background (bool (default: False)) – If True, the centroid of the background label (0) is included in the output.

Join SpatialElement(s) and table together in SQL like manner.

The function allows the user to perform SQL like joins of SpatialElements and a table. The elements are not returned together in one dataframe-like structure, but instead filtered elements are returned. To determine matches, for the SpatialElement the index is used and for the table the region key column and instance key column. The elements are not overwritten in the SpatialData object.

The following joins are supported: 'left', 'left_exclusive', 'inner', 'right' and 'right_exclusive'. In case of a 'left' join the SpatialElements are returned in a dictionary as is while the table is filtered to only include matching rows. In case of 'left_exclusive' join None is returned for table while the SpatialElements returned are filtered to only include indices not present in the table. The cases for 'right' joins are symmetric to the 'left' joins. In case of an 'inner' join of SpatialElement(s) and a table, for each an element is returned only containing the rows that are present in both the SpatialElement and table.

For Points and Shapes elements every valid join for argument how is supported. For Labels elements only the 'left' and 'right_exclusive' joins are supported. For Labels, the background label (0) is not included in the output and it will not be returned.

sdata (SpatialData | None (default: None)) – SpatialData object containing all the elements and tables. This parameter can be None; in such case the both the names and values for the elements and the table must be provided.

spatial_element_names (str | list[str] | None (default: None)) – Required. The name(s) of the spatial elements to be joined with the table. If a list of names, and if sdata isNone, the indices must match with the list of SpatialElements passed on by the argument elements.

None, the indices must match with the list of SpatialElements passed on by the argument elements.

spatial_elements (DataArray | DataTree | GeoDataFrame | DataFrame | list[DataArray | DataTree | GeoDataFrame | DataFrame] | None (default: None)) – This parameter should be speficied exactly when sdata is None. The SpatialElement(s) to be joined with the table. In case of a list of SpatialElements the indices must match exactly with the indices in the list of spatial_element_name.

table_name (str | None (default: None)) – The name of the table to join with the spatial elements. Optional, table can be provided instead.

table (AnnData | None (default: None)) – The table to join with the spatial elements. When sdata is not None, table_name can be used instead.

how (Literal['left', 'left_exclusive', 'inner', 'right', 'right_exclusive'] (default: 'left')) – The type of SQL like join to perform, default is 'left'. Options are 'left', 'left_exclusive', 'inner', 'right' and 'right_exclusive'.

match_rows (Literal['no', 'left', 'right'] (default: 'no')) – Whether to match the indices of the element and table and if so how. If 'left', element_indices take priority and if 'right' table instance ids take priority.

tuple[dict[str, Any], AnnData]

: A tuple containing the joined elements as a dictionary and the joined table as an AnnData object.

: A tuple containing the joined elements as a dictionary and the joined table as an AnnData object.

ValueError – If spatial_element_names is not provided.

ValueError – If sdata is None but spatial_elements is not None; if sdata is not None, but spatial_elements is None.

ValueError – If table_name is provided but not present in the SpatialData object, or if table_name is provided but sdata is None.

ValueError – If not exactly one of table_name and table is provided.

ValueError – If no valid elements are provided for the join operation.

ValueError – If the provided join type is not supported.

ValueError – If an incorrect value is given for match_rows.

Function to match elements to a table.

Function to join spatial elements with a table.

Filter the elements and make the indices match those in the table.

sdata (SpatialData) – SpatialData object

element_name (str | list[str]) – The name(s) of the spatial elements to be joined with the table. Not supported for Label elements.

table_name (str) – The name of the table to join with the spatial elements.

tuple[dict[str, Any], AnnData]

: A tuple containing the joined elements as a dictionary and the joined table as an AnnData object.

: A tuple containing the joined elements as a dictionary and the joined table as an AnnData object.

Function to match a table to a spatial element.

General function, to join spatial elements with a table with more control.

Filter the table and reorders the rows to match the instances (rows/labels) of the specified SpatialElement.

sdata (SpatialData) – SpatialData object

element_name (str) – The name of the spatial elements to be joined with the table.

table_name (str (default: 'table')) – The name of the table to match to the element.

: Table with the rows matching the instances of the element

: Table with the rows matching the instances of the element

Function to match a spatial element to a table.

General function, to join spatial elements with a table with more control.

Filter the elements of a SpatialData object to match only the rows present in the table.

sdata (SpatialData) – SpatialData object containing all the elements and tables.

table (AnnData | None (default: None)) – The table to join with the spatial elements. Has precedence over table_name.

table_name (str) – The name of the table to join with the SpatialData object if table is not provided. If table is provided, table_name is used to name the table in the returned SpatialData object.

how (Literal['left', 'left_exclusive', 'inner', 'right', 'right_exclusive'] (default: 'right')) – The type of join to perform. See spatialdata.join_spatialelement_table(). Default is “right”.

Concatenate a list of spatial data objects.

sdatas (Iterable[SpatialData] | dict[str, SpatialData]) – The spatial data objects to concatenate. The names of the elements across the SpatialData objects must be unique. If they are not unique, you can pass a dictionary with the suffixes as keys and the spatial data objects as values. This will rename the names of each SpatialElement to ensure uniqueness of names across SpatialData objects. See more on the notes.

region_key (str | None (default: None)) – The key to use for the region column in the concatenated object. If None and all region_keys are the same, the region_key is used.

instance_key (str | None (default: None)) – The key to use for the instance column in the concatenated object. If None and all instance_keys are the same, the instance_key is used.

concatenate_tables (bool (default: False)) – Whether to merge the tables in case of having the same element name.

obs_names_make_unique (bool (default: True)) – Whether to make the obs_names unique by calling AnnData.obs_names_make_unique() on each table of the concatenated object. If you passed a dictionary with the suffixes as keys and the SpatialData objects as values and if concatenate_tables is True, the obs_names will be made unique by adding the corresponding suffix instead.

modify_tables_inplace (bool (default: False)) – Whether to modify the tables in place. If True, the tables will be modified in place. If False, the tables will be copied before modification. Copying is enabled by default but can be disabled for performance reasons.

attrs_merge (Union[Literal['same', 'unique', 'first', 'only'], Callable[[list[dict[Any, Any]]], dict[Any, Any]], None] (default: None)) – How the elements of .attrs are selected. Uses the same set of strategies as the uns_merge argument of [anndata.concat](https://anndata.readthedocs.io/en/latest/generated/anndata.concat.html)

kwargs (Any) – See anndata.concat() for more details.

: The concatenated spatialdata.SpatialData object.

: The concatenated spatialdata.SpatialData object.

If you pass a dictionary with the suffixes as keys and the SpatialData objects as values, the names of each SpatialElement will be renamed to ensure uniqueness of names across SpatialData objects by adding the corresponding suffix. To ensure the matching between existing table annotations, the region metadata of each table, and the values of the region_key column in each table, will be altered by adding the suffix. In addition, the obs_names of each table will be altered (a suffix will be added). Finally, a suffix will be added to the name of each table iff rename_tables is False.

If you need more control in the renaming, please give us feedback, as we are still trying to find the right balance between ergonomics and control. Also, you are welcome to copy and adjust the code of _fix_ensure_unique_element_names() directly.

Transform a SpatialElement using the transformation to a coordinate system, and returns the transformed element.

data (Any) – SpatialElement to transform.

transformation (BaseTransformation | None (default: None)) – The transformation to apply to the element. This parameter can be used only when maintain_positioning=True, otherwise to_coordinate_system must be used.

maintain_positioning (bool (default: False)) – The default and recommended behavior is to leave this parameter to False. If True, in the transformed element, each transformation that was present in the original element will beprepended with the inverse of the transformation used to transform the data (i.e. the current transformation for which .transform() is called). In this way the data is transformed but the positioning (for each coordinate system) is maintained. A use case is changing the orientation/scale/etc. of the data but keeping the alignment of the data within each coordinate system. If False, the data is transformed and the positioning changes; only the coordinate system in which thedata is transformed to is kept. For raster data, the translation part of the transformation is assigned to the element (see Notes below for more details). Furthermore, for raster data, the returned object will have a translation to take into account for the pixel (0, 0) position. Also, rotated raster data will be padded in the corners with a black color, such padding will be reflected into the rotation. Please see notes for more details of how this parameter interact with xarray.DataArray for raster data.

The default and recommended behavior is to leave this parameter to False.

prepended with the inverse of the transformation used to transform the data (i.e. the current transformation for which .transform() is called). In this way the data is transformed but the positioning (for each coordinate system) is maintained. A use case is changing the orientation/scale/etc. of the data but keeping the alignment of the data within each coordinate system.

data is transformed to is kept. For raster data, the translation part of the transformation is assigned to the element (see Notes below for more details). Furthermore, for raster data, the returned object will have a translation to take into account for the pixel (0, 0) position. Also, rotated raster data will be padded in the corners with a black color, such padding will be reflected into the rotation. Please see notes for more details of how this parameter interact with xarray.DataArray for raster data.

to_coordinate_system (str | None (default: None)) – The coordinate system to which the data should be transformed. The coordinate system must be present in the element.

: SpatialElement: Transformed SpatialElement.

: SpatialElement: Transformed SpatialElement.

An affine transformation contains a linear transformation and a translation. For raster types, only the linear transformation is applied to the data (e.g. the data is rotated or resized), but not the translation part. This means that calling Translation(…).transform(raster_element) will have the same effect as pre-pending the translation to each transformation of the raster element (if maintain_positioning=True), or assigning this translation to the element in the new coordinate system (if maintain_positioning=False). Analougous considerations apply to the black corner padding due to the rotation part of the transformation. We are considering to change this behavior by letting translations modify the coordinates stored with xarray.DataArray; this is tracked here: scverse/spatialdata#308

Rasterize a SpatialData object or a SpatialElement (image, labels, points, shapes).

data (SpatialData | DataArray | DataTree | GeoDataFrame | DataFrame | str) – The SpatialData object or SpatialElement to rasterize. In alternative, the name of the SpatialElement in the SpatialData object, when the SpatialData object is passed to values_sdata.

axes (tuple[str, ...]) – The axes that min_coordinate and max_coordinate refer to.

min_coordinate (list[int | float] | ndarray[tuple[Any, ...], dtype[floating[Any]]]) – The minimum coordinates of the bounding box.

max_coordinate (list[int | float] | ndarray[tuple[Any, ...], dtype[floating[Any]]]) – The maximum coordinates of the bounding box.

target_coordinate_system (str) – The coordinate system in which we define the bounding box. This will also be the coordinate system of the produced rasterized image.

target_unit_to_pixels (float | None (default: None)) – The number of pixels per unit that the target image should have. It is mandatory to specify precisely one of the following options: target_unit_to_pixels, target_width, target_height, target_depth.

target_width (float | None (default: None)) – The width of the target image in units. It is mandatory to specify precisely one of the following options: target_unit_to_pixels, target_width, target_height, target_depth.

target_height (float | None (default: None)) – The height of the target image in units. It is mandatory to specify precisely one of the following options: target_unit_to_pixels, target_width, target_height, target_depth.

target_depth (float | None (default: None)) – The depth of the target image in units. It is mandatory to specify precisely one of the following options: target_unit_to_pixels, target_width, target_height, target_depth.

sdata (SpatialData | None (default: None)) – SpatialData object containing the values to aggregate if value_key refers to values from a table. Must be None when data is a SpatialData object.

value_key (str | None (default: None)) – Name of the column containing the values to aggregate; can refer both to numerical or categorical values. The key can be: the name of a column(s) in the dataframe (Dask DataFrame for points or GeoDataFrame for shapes); the name of obs column(s) in the associated AnnData table (for points, shapes, and labels); the name of a var(s), referring to the column(s) of the X matrix in the table (for points, shapes, and labels). See the notes for more details on the default behavior. Must be None when data is a SpatialData object.

Name of the column containing the values to aggregate; can refer both to numerical or categorical values.

the name of a column(s) in the dataframe (Dask DataFrame for points or GeoDataFrame for shapes);

the name of obs column(s) in the associated AnnData table (for points, shapes, and labels);

the name of a var(s), referring to the column(s) of the X matrix in the table (for points, shapes, and labels).

See the notes for more details on the default behavior. Must be None when data is a SpatialData object.

table_name (str | None (default: None)) – The table optionally containing the value_key and the name of the table in the returned SpatialData object. Must be None when data is a SpatialData object, otherwise it assumes the default value of 'table'.

return_regions_as_labels (bool (default: False)) – By default, single-scale images of shape (c, y, x) are returned. If True, returns labels, shapes and points as labels of shape (y, x) as opposed to an image of shape (c, y, x). Images are always returned as images, and multiscale raster data is always returned as single-scale data.

agg_func (str | Reduction | None (default: None)) – Available only when rasterizing points and shapes. A reduction function from datashader (its name, or a Callable). See the notes for more details on the default behavior. Must be None when data is a SpatialData object.

return_single_channel (bool | None (default: None)) – Only used when rasterizing points and shapes and when value_key refers to a categorical column. If False, each category will be rasterized in a separate channel.

SpatialData | DataArray

: The rasterized SpatialData object or SpatialData supported DataArray. Each SpatialElement will be rasterized into a DataArray (not a DataTree). So if a SpatialData object with elements is passed, a SpatialData object with single-scale images and labels will be returned. When return_regions_as_labels is True, the returned DataArray object will have an attribute called label_index_to_category that maps the label index to the category name. You can access it via returned_data.attrs["label_index_to_category"]. The returned labels will start from 1 (0 is reserved for the background), and will be contiguous.

: The rasterized SpatialData object or SpatialData supported DataArray. Each SpatialElement will be rasterized into a DataArray (not a DataTree). So if a SpatialData object with elements is passed, a SpatialData object with single-scale images and labels will be returned.

When return_regions_as_labels is True, the returned DataArray object will have an attribute called label_index_to_category that maps the label index to the category name. You can access it via returned_data.attrs["label_index_to_category"]. The returned labels will start from 1 (0 is reserved for the background), and will be contiguous.

For images and labels, the parameters value_key, table_name, agg_func, and return_single_channel are not used.

Instead, when rasterizing shapes and points, the following table clarifies the default datashader reduction used for various combinations of parameters.

In particular, the first two rows refer to the default behavior when the parameters (value_key, ‘table_name’, returned_single_channel, agg_func) are kept to their default values.

Explicitly, the default behaviors are as follows.

for points, each pixel counts the number of points belonging to it, (the count function is applied to an artificial column of ones);

for shapes, each pixel gets a single index among the ones of the shapes that intersect it (the index of the shapes is interpreted as a categorical column and then the first function is used).

Rasterizes grid-like binned shapes/points annotated by a table (e.g. Visium HD data).

sdata (SpatialData) – The spatial data object containing the grid-like binned element to be rasterized.

bins (str) – The name SpatialElement which defines the grid-like bins.

table_name (str) – The name of the table annotating the SpatialElement.

col_key (str) – Name of a column in sdata[table_name].obs containing the column indices (integer) for the bins.

row_key (str) – Name of a column in sdata[table_name].obs containing the row indices (integer) for the bins.

value_key (str | list[str] | None (default: None)) – The key(s) (obs columns/var names) in the table that will be used to rasterize the bins. If None, all the var names will be used, and the returned object will be lazily constructed. Ignored if return_region_as_labels is True.

return_regions_as_labels – If False this function returns a xarray.DataArray of shape (c, y, x) with dimension of c equal to the number of key(s) specified in value_key, or the number of var names in table_name if value_key is None. If True, will return labels of shape (y, x), where each bin of the bins element will be represented as a pixel. The table by default will not be set to annotate the new rasterized labels; this can be achieved using the helper function spatialdata.rasterize_bins_link_table_to_labels().

: A spatial image object created by rasterizing the specified bins from the spatial data.

: A spatial image object created by rasterizing the specified bins from the spatial data.

Before calling this function you should ensure that the data geometries are organized in grid-like bins (e.g. Visium HD data, but not Visium data). Also you should ensure that bin indices (integer) are defined in the .obs dataframe of the table associated with the spatial geometries. If variables from table.X are being rasterized (typically, gene counts), then the table should be a csc_matrix matrix (this can be done by calling sdata[table_name].X = sdata[table_name].X.tocsc()).

The returned image will have one pixel for each bin, and a coordinate transformation to map the image to the original data orientation. In particular, the bins of Visium HD data are in a grid that is slightly rotated; the coordinate transformation will adjust for this, so that the returned data is aligned to the original geometries.

If spatialdata-plot is used to visualized the returned image, the parameter scale='full' needs to be passed to .render_shapes(), to disable an automatic rasterization that would confict with the rasterization performed here.

Change the annotation target of the table to the rasterized labels.

This function should be called after having rasterized the bins (calling rasterize_bins() with return_regions_as_labels=True) and after having added the rasterized labels to the spatial data object.

sdata (SpatialData) – The spatial data object containing the rasterized labels.

table_name (str) – The name of the table to be annotated.

rasterized_labels_name (str) – The name of the rasterized labels in the spatial data object.

Convert a set of geometries (2D/3D labels, 2D shapes) to approximated circles/spheres.

data (DataArray | DataTree | GeoDataFrame | DataFrame) – The SpatialElement representing the geometries to approximate as circles/spheres.

radius (float | ndarray[tuple[Any, ...], dtype[floating[Any]]] | None (default: None)) – Radius/radii for the circles. For points elements, radius can either be specified as an argument, or be a columnof the dataframe. For non-points elements, radius must be None.

of the dataframe. For non-points elements, radius must be None.

: The approximated circles/spheres.

: The approximated circles/spheres.

The approximation is done by computing the centroids and the area/volume of the geometries. The geometries are then replaced by circles/spheres with the same centroids and area/volume.

Convert a set of geometries (2D labels, 2D shapes) to approximated 2D polygons/multypolygons.

For optimal performance when converting rasters (xarray.DataArray or datatree.DataTree) to polygons, it is recommended to configure Dask to use ‘processes’ rather than ‘threads’. For example, you can set this configuration with:

data (DataArray | DataTree | GeoDataFrame | DataFrame) – The SpatialElement representing the geometries to approximate as 2D polygons/multipolygons.

buffer_resolution (int | None (default: None)) – Used only when constructing polygons from circles. Value of the resolution parement for the buffer() internal call.

: The approximated 2D polygons/multipolygons in the specified coordinate system.

: The approximated 2D polygons/multipolygons in the specified coordinate system.

Aggregate values by given region.

values_sdata (SpatialData | None (default: None)) – SpatialData object containing the values to aggregate: if None, values must be a SpatialElement; if not None, values must be a string.

values (DataFrame | GeoDataFrame | DataArray | DataTree | str) – The values to aggregate: if values_sdata is None, must be a SpatialElement, otherwise must be a string specifying the name of the SpatialElement in values_sdata

by_sdata (SpatialData | None (default: None)) – Regions to aggregate by: if None, by must be a SpatialElement; if not None, by must be a string.

by (GeoDataFrame | DataArray | DataTree | str) – The regions to aggregate by: if by_sdata is None, must be a SpatialElement, otherwise must be a string specifying the name of the SpatialElement in by_sdata

value_key (list[str] | str | None (default: None)) – Name (or list of names) of the columns containing the values to aggregate; can refer both to numerical or categorical values. If the values are categorical, value_key can’t be a list. The key can be: the name of a column(s) in the dataframe (Dask DataFrame for points or GeoDataFrame for shapes); the name of obs column(s) in the associated AnnData table (for points, shapes and labels); the name of a var(s), referring to the column(s) of the X matrix in the table (for points, shapes and labels). If nothing is passed here, it defaults to the equivalent of a column of ones. Defaults to FEATURE_KEY for points (if present).

Name (or list of names) of the columns containing the values to aggregate; can refer both to numerical or categorical values. If the values are categorical, value_key can’t be a list.

the name of a column(s) in the dataframe (Dask DataFrame for points or GeoDataFrame for shapes);

the name of obs column(s) in the associated AnnData table (for points, shapes and labels);

the name of a var(s), referring to the column(s) of the X matrix in the table (for points, shapes and labels).

If nothing is passed here, it defaults to the equivalent of a column of ones. Defaults to FEATURE_KEY for points (if present).

agg_func (str | list[str] (default: 'sum')) – Aggregation function to apply over point values, e.g. "mean", "sum", "count". Passed to pandas.DataFrame.groupby.agg() or to xrspatial.zonal_stats() according to the type of values.

target_coordinate_system (str (default: 'global')) – Coordinate system to transform to before aggregating.

fractions (bool (default: False)) – Adjusts for partial areas overlap between regions in values and by. More precisely: in the case in which a region in by partially overlaps with a region in values, this setting specifies whether the value to aggregate should be considered as it is (fractions = False) or it is to be multiplied by the following ratio: “area of the intersection between the two regions” / “area of the region in values”. Additional details: default is fractions = False. when aggregating points this parameter must be left to False, as the points don’t have area (otherwisea table of zeros would be obtained); for categorical values "count" and "sum" are equivalent when fractions = False, but whenfractions = True, "count" and "sum" are different: count would give not meaningful results and so it’s not allowed, while "sum" actually sums the values of the intersecting regions, and should therefore be used. aggregating categorical values with agg_func = "mean" is not allowed as it give not meaningful results.

Adjusts for partial areas overlap between regions in values and by. More precisely: in the case in which a region in by partially overlaps with a region in values, this setting specifies whether the value to aggregate should be considered as it is (fractions = False) or it is to be multiplied by the following ratio: “area of the intersection between the two regions” / “area of the region in values”.

default is fractions = False.

a table of zeros would be obtained);

fractions = True, "count" and "sum" are different: count would give not meaningful results and so it’s not allowed, while "sum" actually sums the values of the intersecting regions, and should therefore be used.

aggregating categorical values with agg_func = "mean" is not allowed as it give not meaningful results.

region_key (str (default: 'region')) – Name that will be given to the new region column in the returned aggregated table.

instance_key (str (default: 'instance_id')) – Name that will be given to the new instance id column in the returned aggregated table.

deepcopy (bool (default: True)) – Whether to deepcopy the shapes in the returned SpatialData object. If the shapes are large (e.g. large multiscale labels), you may consider disabling the deepcopy to use a lazy Dask representation.

table_name (str | None (default: None)) – The table optionally containing the value_key and the name of the table in the returned SpatialData object.

buffer_resolution (int (default: 16)) – Resolution parameter to pass to the of the .buffer() method to convert circles to polygons. A higher value results in a more accurate representation of the circle, but also in a more complex polygon and computation.

kwargs (Any) – Additional keyword arguments to pass to xrspatial.zonal_stats().

: Returns a SpatialData object with the by shapes as SpatialElement and a table with the aggregated values annotating the shapes. If value_key refers to a categorical variable, the table in the SpaitalData object has shape (by.shape[0], <n categories>).

: Returns a SpatialData object with the by shapes as SpatialElement and a table with the aggregated values annotating the shapes.

If value_key refers to a categorical variable, the table in the SpaitalData object has shape (by.shape[0], <n categories>).

This function returns a SpatialData object, so to access the aggregated table you can use the table attribute`.

The shapes in the returned SpatialData objects are a reference to the original one. If you want them to be a different object you can do a deepcopy manually (this loads the data into memory), or you can save the SpatialData object to disk and reload it (this keeps the data lazily represented).

When aggregation points by shapes, the current implementation loads all the points into memory and thus could lead to a large memory usage. This Github issue scverse/spatialdata#210 keeps track of the changes required to address this behavior.

Apply a callable to raster data.

Applies a func callable to raster data. If blockwise is set to True, distributed processing will be achieved with:

dask.array.map_overlap() if depth is not None

dask.array.map_blocks(), if depth is None

otherwise func is applied to the full data.

data (DataArray | DataTree) – The data to process. It can be a xarray.DataArray or datatree.DataTree. If it’s a DataTree, the callable is applied to the first scale (scale0, the full-resolution data).

func (Callable[[Array], Array]) – The callable that is applied to the data.

func_kwargs (Mapping[str, Any] (default: mappingproxy({}))) – Additional keyword arguments to pass to the callable func.

blockwise (bool (default: True)) – If True, func will be distributed with dask.array.map_overlap() or dask.array.map_blocks(), otherwise func is applied to the full data. If False, depth, chunks and kwargs are ignored.

depth (int | tuple[int, ...] | dict[int, int] | None (default: None)) – Specifies the overlap between chunks, i.e. the number of elements that each chunk should share with its neighboring chunks. If not None, distributed processing will be achieved with dask.array.map_overlap(), otherwise with dask.array.map_blocks().

chunks (tuple[tuple[int, ...], ...] | None (default: None)) – Chunk shape of resulting blocks if the callable does not preserve the data shape. For example, if the input block has shape: (3,100,100) and the resulting block after the map_raster call has shape: (1, 100,100), the argument chunks should be passed accordingly. Passed to dask.array.map_overlap() or dask.array.map_blocks(). Ignored if blockwise is False.

c_coords (Iterable[int] | Iterable[str] | None (default: None)) – The channel coordinates for the output data. If not provided, the channel coordinates of the input data are used. If the callable func is expected to change the number of channel coordinates, this argument should be provided, otherwise will default to range(len(output_coords)).

dims (tuple[str, ...] | None (default: None)) – The dimensions of the output data. If not provided, the dimensions of the input data are used. It must be specified if the callable changes the data dimensions, e.g. ('c', 'y', 'x') -> ('y', 'x').

transformations (dict[str, Any] | None (default: None)) – The transformations of the output data. If not provided, the transformations of the input data are copied to the output data. It should be specified if the callable changes the data transformations.

relabel (bool (default: True)) – Whether to relabel the blocks of the output data. This option is ignored when the output data is not a labels layer (i.e., when dims does not contain c). It is recommended to enable relabeling if func returns labels that are not unique across chunks. Relabeling will be done by performing a bit shift. When a cell or entity to be labeled is split between two adjacent chunks, the current implementation does not assign the same label across blocks. See scverse/spatialdata#664 for discussion.

kwargs (Any) – Additional keyword arguments to pass to dask.array.map_overlap() or dask.array.map_blocks(). Ignored if blockwise is set to False.

: The processed data as a xarray.DataArray.

: The processed data as a xarray.DataArray.

Remove padding from a raster type that was eventually added by the rotation component of a transformation.

raster (DataArray | DataTree) – The raster to unpad. Contiguous zero values are considered padding.

: The unpadded raster.

: The unpadded raster.

Relabels integers in a Dask array sequentially.

This function assigns sequential labels to the integers in a Dask array starting from 1. For example, if the unique values in the input array are [0, 9, 5], they will be relabeled to [0, 1, 2] respectively. Note that currently if a cell or entity to be labeled is split across adjacent chunks the same label is not assigned to the cell across blocks. See discussion scverse/spatialdata#664.

arr (Array) – input array.

: The relabeled array.

: The relabeled array.

Check if two data extents, as returned by get_extent() are equal up to approximation errors.

extent0 (dict[str, tuple[float, float]]) – The first data extent.

extent1 (dict[str, tuple[float, float]]) – The second data extent.

atol (float (default: 0.1)) – The absolute tolerance to use when comparing the extents.

: Whether the extents are equal or not.

: Whether the extents are equal or not.

The default value of atol is currently high because of a bug of rasterize() that makes the extent of the rasterized data slightly different from the extent of the original data. This bug is tracked in scverse/spatialdata#165

Deepcopy a SpatialData or SpatialElement object.

Deepcopy will load the data in memory. Using this function for large Dask-backed objects is discouraged. In that case, please save the SpatialData object to a different disk location and read it back again.

element (SpatialData | DataArray | DataTree | GeoDataFrame | DataFrame | AnnData) – The SpatialData or SpatialElement object to deepcopy

SpatialData | DataArray | DataTree | GeoDataFrame | DataFrame | AnnData

: A deepcopy of the SpatialData or SpatialElement object

: A deepcopy of the SpatialData or SpatialElement object

The order of the columns for a deepcopied points element may be differ from the original one, please see more here: scverse/spatialdata#486

Access the data/attribute of the pyramid levels of a multiscale spatial image.

image (DataTree) – The multiscale spatial image.

attr (str | None (default: None)) – If None, return the data of the pyramid level as a DataArray, if not None, return the specified attribute within the DataArray data.

n (int | None (default: None)) – If not None, return only the n pyramid level.

: The pyramid levels data (or an attribute of it) as a list or a generator.

: The pyramid levels data (or an attribute of it) as a list or a generator.

Sanitize a name to comply with SpatialData naming rules.

This function converts invalid names into valid ones by: 1. Converting to string if not already 2. Removing invalid characters 3. Handling special cases like “__” prefix 4. Ensuring the name is not empty 5. Handling special cases for dataframe columns

See a discussion on the naming rules, and how to avoid naming collisions, here: scverse/spatialdata#707

name (str) – The name to sanitize

is_dataframe_column (bool (default: False)) – Whether this name is for a dataframe column (additional restrictions apply)

: A sanitized version of the name that complies with SpatialData naming rules. If a santized name cannoted be generated, it returns “unnamed”.

: A sanitized version of the name that complies with SpatialData naming rules. If a santized name cannoted be generated, it returns “unnamed”.

Sanitize all keys in an AnnData table to comply with SpatialData naming rules.

This function sanitizes all keys in obs, var, obsm, obsp, varm, varp, uns, and layers while maintaining case-insensitive uniqueness. It can either modify the table in-place or return a new sanitized copy.

See a discussion on the naming rules here: scverse/spatialdata#707

data (AnnData) – The AnnData table to sanitize

inplace (bool (default: True)) – Whether to modify the table in-place or return a new copy

: If inplace is False, returns a new AnnData object with sanitized keys. If inplace is True, returns None as the original object is modified.

: If inplace is False, returns a new AnnData object with sanitized keys. If inplace is True, returns None as the original object is modified.

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
SpatialData
```

Example 2 (unknown):
```unknown
bounding_box_query()
```

Example 3 (unknown):
```unknown
polygon_query()
```

Example 4 (unknown):
```unknown
get_values()
```

Example 5 (unknown):
```unknown
get_element_instances()
```

Example 6 (unknown):
```unknown
get_extent()
```

Example 7 (unknown):
```unknown
get_centroids()
```

Example 8 (unknown):
```unknown
join_spatialelement_table()
```

Example 9 (unknown):
```unknown
match_element_to_table()
```

Example 10 (unknown):
```unknown
match_table_to_element()
```

Example 11 (unknown):
```unknown
match_sdata_to_table()
```

Example 12 (unknown):
```unknown
concatenate()
```

Example 13 (unknown):
```unknown
transform()
```

Example 14 (unknown):
```unknown
rasterize()
```

Example 15 (unknown):
```unknown
rasterize_bins()
```

Example 16 (unknown):
```unknown
rasterize_bins_link_table_to_labels()
```

Example 17 (unknown):
```unknown
to_circles()
```

Example 18 (unknown):
```unknown
to_polygons()
```

Example 19 (unknown):
```unknown
aggregate()
```

Example 20 (unknown):
```unknown
map_raster()
```

Example 21 (unknown):
```unknown
unpad_raster()
```

Example 22 (unknown):
```unknown
relabel_sequential()
```

Example 23 (unknown):
```unknown
are_extents_equal()
```

Example 24 (unknown):
```unknown
get_pyramid_levels()
```

Example 25 (unknown):
```unknown
sanitize_name()
```

Example 26 (unknown):
```unknown
sanitize_table()
```

Example 27 (unknown):
```unknown
SpatialData
```

Example 28 (unknown):
```unknown
SpatialData
```

Example 29 (unknown):
```unknown
sdata.query.bounding_box(...)
```

Example 30 (unknown):
```unknown
GeoDataFrame
```

Example 31 (unknown):
```unknown
SpatialData
```

Example 32 (unknown):
```unknown
min_coordinate
```

Example 33 (unknown):
```unknown
max_coordinate
```

Example 34 (unknown):
```unknown
GeoDataFrame
```

Example 35 (unknown):
```unknown
SpatialData
```

Example 36 (unknown):
```unknown
SpatialData
```

Example 37 (unknown):
```unknown
SpatialData
```

Example 38 (unknown):
```unknown
sdata.query.polygon(...)
```

Example 39 (unknown):
```unknown
GeoDataFrame
```

Example 40 (unknown):
```unknown
SpatialData
```

Example 41 (unknown):
```unknown
MultiPolygon
```

Example 42 (unknown):
```unknown
SpatialData
```

Example 43 (unknown):
```unknown
GeoDataFrame
```

Example 44 (unknown):
```unknown
SpatialData
```

Example 45 (unknown):
```unknown
GeoDataFrame
```

Example 46 (unknown):
```unknown
SpatialData
```

Example 47 (unknown):
```unknown
GeoDataFrame
```

Example 48 (unknown):
```unknown
SpatialData
```

Example 49 (unknown):
```unknown
GeoDataFrame
```

Example 50 (unknown):
```unknown
SpatialData
```

Example 51 (unknown):
```unknown
SpatialElement
```

Example 52 (unknown):
```unknown
coordinate_system
```

Example 53 (unknown):
```unknown
SpatialElement
```

Example 54 (unknown):
```unknown
[minx, miny, maxx, maxy] = [0, 0, 0, 1.414]
```

Example 55 (unknown):
```unknown
[minx, miny, maxx, maxy] = [-0.707, 0, 0.707, 1.414]
```

Example 56 (unknown):
```unknown
GeoDataFrame
```

Example 57 (unknown):
```unknown
Multipolygon
```

Example 58 (unknown):
```unknown
SpatialData
```

Example 59 (unknown):
```unknown
'left_exclusive'
```

Example 60 (unknown):
```unknown
'right_exclusive'
```

Example 61 (unknown):
```unknown
'left_exclusive'
```

Example 62 (unknown):
```unknown
'right_exclusive'
```

Example 63 (unknown):
```unknown
SpatialData
```

Example 64 (unknown):
```unknown
GeoDataFrame
```

Example 65 (unknown):
```unknown
GeoDataFrame
```

Example 66 (unknown):
```unknown
spatial_element_name
```

Example 67 (unknown):
```unknown
'left_exclusive'
```

Example 68 (unknown):
```unknown
'right_exclusive'
```

Example 69 (unknown):
```unknown
'left_exclusive'
```

Example 70 (unknown):
```unknown
'right_exclusive'
```

Example 71 (unknown):
```unknown
spatial_element_names
```

Example 72 (unknown):
```unknown
spatial_elements
```

Example 73 (unknown):
```unknown
spatial_elements
```

Example 74 (unknown):
```unknown
SpatialData
```

Example 75 (unknown):
```unknown
match_element_to_table
```

Example 76 (unknown):
```unknown
join_spatialelement_table
```

Example 77 (unknown):
```unknown
SpatialData
```

Example 78 (unknown):
```unknown
match_table_to_element
```

Example 79 (unknown):
```unknown
join_spatialelement_table
```

Example 80 (unknown):
```unknown
SpatialData
```

Example 81 (unknown):
```unknown
match_element_to_table
```

Example 82 (unknown):
```unknown
join_spatialelement_table
```

Example 83 (unknown):
```unknown
SpatialData
```

Example 84 (unknown):
```unknown
SpatialData
```

Example 85 (unknown):
```unknown
'left_exclusive'
```

Example 86 (unknown):
```unknown
'right_exclusive'
```

Example 87 (unknown):
```unknown
spatialdata.join_spatialelement_table()
```

Example 88 (unknown):
```unknown
SpatialData
```

Example 89 (unknown):
```unknown
SpatialData
```

Example 90 (unknown):
```unknown
SpatialData
```

Example 91 (unknown):
```unknown
SpatialData
```

Example 92 (unknown):
```unknown
SpatialElement
```

Example 93 (unknown):
```unknown
SpatialData
```

Example 94 (unknown):
```unknown
instance_key
```

Example 95 (unknown):
```unknown
AnnData.obs_names_make_unique()
```

Example 96 (unknown):
```unknown
SpatialData
```

Example 97 (unknown):
```unknown
concatenate_tables
```

Example 98 (unknown):
```unknown
anndata.concat()
```

Example 99 (unknown):
```unknown
SpatialData
```

Example 100 (unknown):
```unknown
spatialdata.SpatialData
```

Example 101 (unknown):
```unknown
SpatialData
```

Example 102 (unknown):
```unknown
SpatialElement
```

Example 103 (unknown):
```unknown
SpatialData
```

Example 104 (unknown):
```unknown
rename_tables
```

Example 105 (unknown):
```unknown
_fix_ensure_unique_element_names()
```

Example 106 (unknown):
```unknown
BaseTransformation
```

Example 107 (unknown):
```unknown
maintain_positioning=True
```

Example 108 (unknown):
```unknown
to_coordinate_system
```

Example 109 (unknown):
```unknown
SpatialData
```

Example 110 (unknown):
```unknown
SpatialElement
```

Example 111 (unknown):
```unknown
SpatialData
```

Example 112 (unknown):
```unknown
GeoDataFrame
```

Example 113 (unknown):
```unknown
SpatialData
```

Example 114 (unknown):
```unknown
SpatialElement
```

Example 115 (unknown):
```unknown
SpatialElement
```

Example 116 (unknown):
```unknown
SpatialData
```

Example 117 (unknown):
```unknown
SpatialData
```

Example 118 (unknown):
```unknown
values_sdata
```

Example 119 (unknown):
```unknown
min_coordinate
```

Example 120 (unknown):
```unknown
max_coordinate
```

Example 121 (unknown):
```unknown
target_unit_to_pixels
```

Example 122 (unknown):
```unknown
target_width
```

Example 123 (unknown):
```unknown
target_height
```

Example 124 (unknown):
```unknown
target_depth
```

Example 125 (unknown):
```unknown
target_unit_to_pixels
```

Example 126 (unknown):
```unknown
target_width
```

Example 127 (unknown):
```unknown
target_height
```

Example 128 (unknown):
```unknown
target_depth
```

Example 129 (unknown):
```unknown
target_unit_to_pixels
```

Example 130 (unknown):
```unknown
target_width
```

Example 131 (unknown):
```unknown
target_height
```

Example 132 (unknown):
```unknown
target_depth
```

Example 133 (unknown):
```unknown
target_unit_to_pixels
```

Example 134 (unknown):
```unknown
target_width
```

Example 135 (unknown):
```unknown
target_height
```

Example 136 (unknown):
```unknown
target_depth
```

Example 137 (unknown):
```unknown
SpatialData
```

Example 138 (unknown):
```unknown
SpatialData
```

Example 139 (unknown):
```unknown
SpatialData
```

Example 140 (unknown):
```unknown
GeoDataFrame
```

Example 141 (unknown):
```unknown
SpatialData
```

Example 142 (unknown):
```unknown
SpatialData
```

Example 143 (unknown):
```unknown
SpatialData
```

Example 144 (unknown):
```unknown
SpatialData
```

Example 145 (unknown):
```unknown
SpatialData
```

Example 146 (unknown):
```unknown
SpatialData
```

Example 147 (unknown):
```unknown
SpatialElement
```

Example 148 (unknown):
```unknown
SpatialData
```

Example 149 (unknown):
```unknown
SpatialData
```

Example 150 (unknown):
```unknown
return_regions_as_labels
```

Example 151 (unknown):
```unknown
label_index_to_category
```

Example 152 (unknown):
```unknown
returned_data.attrs["label_index_to_category"]
```

Example 153 (unknown):
```unknown
return_single_channel
```

Example 154 (unknown):
```unknown
returned_single_channel
```

Example 155 (unknown):
```unknown
SpatialData
```

Example 156 (unknown):
```unknown
sdata[table_name].obs
```

Example 157 (unknown):
```unknown
sdata[table_name].obs
```

Example 158 (unknown):
```unknown
return_region_as_labels
```

Example 159 (unknown):
```unknown
xarray.DataArray
```

Example 160 (unknown):
```unknown
spatialdata.rasterize_bins_link_table_to_labels()
```

Example 161 (unknown):
```unknown
sdata[table_name].X = sdata[table_name].X.tocsc()
```

Example 162 (unknown):
```unknown
spatialdata-plot
```

Example 163 (unknown):
```unknown
scale='full'
```

Example 164 (unknown):
```unknown
.render_shapes()
```

Example 165 (unknown):
```unknown
rasterize_bins()
```

Example 166 (unknown):
```unknown
return_regions_as_labels=True
```

Example 167 (unknown):
```unknown
SpatialData
```

Example 168 (unknown):
```unknown
GeoDataFrame
```

Example 169 (unknown):
```unknown
GeoDataFrame
```

Example 170 (unknown):
```unknown
xarray.DataArray
```

Example 171 (unknown):
```unknown
datatree.DataTree
```

Example 172 (python):
```python
>>> import dask
>>> dask.config.set(scheduler='processes')
```

Example 173 (unknown):
```unknown
GeoDataFrame
```

Example 174 (unknown):
```unknown
GeoDataFrame
```

Example 175 (unknown):
```unknown
SpatialData
```

Example 176 (unknown):
```unknown
GeoDataFrame
```

Example 177 (unknown):
```unknown
values_sdata
```

Example 178 (unknown):
```unknown
values_sdata
```

Example 179 (unknown):
```unknown
SpatialData
```

Example 180 (unknown):
```unknown
GeoDataFrame
```

Example 181 (unknown):
```unknown
GeoDataFrame
```

Example 182 (unknown):
```unknown
FEATURE_KEY
```

Example 183 (unknown):
```unknown
pandas.DataFrame.groupby.agg()
```

Example 184 (unknown):
```unknown
xrspatial.zonal_stats()
```

Example 185 (unknown):
```unknown
fractions = False
```

Example 186 (unknown):
```unknown
fractions = False
```

Example 187 (unknown):
```unknown
fractions = False
```

Example 188 (unknown):
```unknown
fractions = True
```

Example 189 (unknown):
```unknown
agg_func = "mean"
```

Example 190 (unknown):
```unknown
'instance_id'
```

Example 191 (unknown):
```unknown
SpatialData
```

Example 192 (unknown):
```unknown
SpatialData
```

Example 193 (unknown):
```unknown
xrspatial.zonal_stats()
```

Example 194 (unknown):
```unknown
SpatialData
```

Example 195 (unknown):
```unknown
SpatialData
```

Example 196 (unknown):
```unknown
SpaitalData
```

Example 197 (python):
```python
by.shape[0]
```

Example 198 (unknown):
```unknown
SpatialData
```

Example 199 (unknown):
```unknown
SpatialData
```

Example 200 (unknown):
```unknown
SpatialData
```

Example 201 (unknown):
```unknown
dask.array.map_overlap()
```

Example 202 (unknown):
```unknown
dask.array.map_blocks()
```

Example 203 (unknown):
```unknown
xarray.DataArray
```

Example 204 (unknown):
```unknown
datatree.DataTree
```

Example 205 (unknown):
```unknown
mappingproxy({})
```

Example 206 (unknown):
```unknown
dask.array.map_overlap()
```

Example 207 (unknown):
```unknown
dask.array.map_blocks()
```

Example 208 (unknown):
```unknown
dask.array.map_overlap()
```

Example 209 (unknown):
```unknown
dask.array.map_blocks()
```

Example 210 (unknown):
```unknown
shape: (3,100,100)
```

Example 211 (unknown):
```unknown
shape: (1, 100,100)
```

Example 212 (unknown):
```unknown
dask.array.map_overlap()
```

Example 213 (unknown):
```unknown
dask.array.map_blocks()
```

Example 214 (unknown):
```unknown
range(len(output_coords))
```

Example 215 (unknown):
```unknown
('c', 'y', 'x') -> ('y', 'x')
```

Example 216 (unknown):
```unknown
dask.array.map_overlap()
```

Example 217 (unknown):
```unknown
dask.array.map_blocks()
```

Example 218 (unknown):
```unknown
xarray.DataArray
```

Example 219 (unknown):
```unknown
get_extent()
```

Example 220 (unknown):
```unknown
rasterize()
```

Example 221 (unknown):
```unknown
SpatialData
```

Example 222 (unknown):
```unknown
GeoDataFrame
```

Example 223 (unknown):
```unknown
SpatialData
```

Example 224 (unknown):
```unknown
GeoDataFrame
```

Example 225 (unknown):
```unknown
>>> sanitize_name("my@invalid#name")
'my_invalid_name'
>>> sanitize_name("__private")
'private'
>>> sanitize_name("_index", is_dataframe_column=True)
'index'
```

Example 226 (python):
```python
>>> import anndata as ad
>>> adata = ad.AnnData(obs=pd.DataFrame({"@invalid#": [1, 2]}))
>>> # Create a new sanitized copy
>>> sanitized = sanitize_table(adata)
>>> print(sanitized.obs.columns)
Index(['invalid_'], dtype='object')
>>> # Or modify in-place
>>> sanitize_table(adata, inplace=True)
>>> print(adata.obs.columns)
Index(['invalid_'], dtype='object')
```

Example 227 (unknown):
```unknown
bounding_box_query()
```

Example 228 (unknown):
```unknown
polygon_query()
```

Example 229 (unknown):
```unknown
get_values()
```

Example 230 (unknown):
```unknown
get_element_instances()
```

Example 231 (unknown):
```unknown
get_extent()
```

Example 232 (unknown):
```unknown
get_centroids()
```

Example 233 (unknown):
```unknown
join_spatialelement_table()
```

Example 234 (unknown):
```unknown
match_element_to_table()
```

Example 235 (unknown):
```unknown
match_table_to_element()
```

Example 236 (unknown):
```unknown
match_sdata_to_table()
```

Example 237 (unknown):
```unknown
concatenate()
```

Example 238 (unknown):
```unknown
transform()
```

Example 239 (unknown):
```unknown
rasterize()
```

Example 240 (unknown):
```unknown
rasterize_bins()
```

Example 241 (unknown):
```unknown
rasterize_bins_link_table_to_labels()
```

Example 242 (unknown):
```unknown
to_circles()
```

Example 243 (unknown):
```unknown
to_polygons()
```

Example 244 (unknown):
```unknown
aggregate()
```

Example 245 (unknown):
```unknown
map_raster()
```

Example 246 (unknown):
```unknown
unpad_raster()
```

Example 247 (unknown):
```unknown
relabel_sequential()
```

Example 248 (unknown):
```unknown
are_extents_equal()
```

Example 249 (unknown):
```unknown
get_pyramid_levels()
```

Example 250 (unknown):
```unknown
sanitize_name()
```

Example 251 (unknown):
```unknown
sanitize_table()
```

---

## Transformations — spatialdata

**URL:** http://127.0.0.1:9179/en/stable/api/transformations.html

**Contents:**
- Transformations
- Contents
- Transformations#

The transformations that can be defined between elements and coordinate systems in SpatialData.

Base class for all transformations.

This function is to allow to call validate_axes() from this file in multiple places while avoiding circular imports.

Bases: BaseTransformation

This function is to allow to call validate_axes() from this file in multiple places while avoiding circular imports.

Bases: BaseTransformation

Transformation that maps input axes to output axes.

map_axis (dict[str, str]) – Dictionary with keys being the input axes and values the output axes.

This function is to allow to call validate_axes() from this file in multiple places while avoiding circular imports.

Bases: BaseTransformation

This function is to allow to call validate_axes() from this file in multiple places while avoiding circular imports.

Bases: BaseTransformation

This function is to allow to call validate_axes() from this file in multiple places while avoiding circular imports.

Bases: BaseTransformation

This function is to allow to call validate_axes() from this file in multiple places while avoiding circular imports.

Bases: BaseTransformation

This function is to allow to call validate_axes() from this file in multiple places while avoiding circular imports.

Transformations utils

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
SpatialData
```

Example 2 (unknown):
```unknown
BaseTransformation
```

Example 3 (unknown):
```unknown
BaseTransformation.validate_axes()
```

Example 4 (unknown):
```unknown
Identity.validate_axes()
```

Example 5 (unknown):
```unknown
MapAxis.validate_axes()
```

Example 6 (unknown):
```unknown
Translation
```

Example 7 (unknown):
```unknown
Translation.validate_axes()
```

Example 8 (unknown):
```unknown
Scale.validate_axes()
```

Example 9 (unknown):
```unknown
Affine.validate_axes()
```

Example 10 (unknown):
```unknown
Sequence.validate_axes()
```

Example 11 (unknown):
```unknown
SpatialData
```

Example 12 (unknown):
```unknown
BaseTransformation
```

Example 13 (unknown):
```unknown
BaseTransformation
```

Example 14 (unknown):
```unknown
BaseTransformation
```

Example 15 (unknown):
```unknown
BaseTransformation
```

Example 16 (unknown):
```unknown
BaseTransformation
```

Example 17 (unknown):
```unknown
BaseTransformation
```

Example 18 (unknown):
```unknown
BaseTransformation
```

Example 19 (unknown):
```unknown
BaseTransformation.validate_axes()
```

Example 20 (unknown):
```unknown
Identity.validate_axes()
```

Example 21 (unknown):
```unknown
MapAxis.validate_axes()
```

Example 22 (unknown):
```unknown
Translation
```

Example 23 (unknown):
```unknown
Translation.validate_axes()
```

Example 24 (unknown):
```unknown
Scale.validate_axes()
```

Example 25 (unknown):
```unknown
Affine.validate_axes()
```

Example 26 (unknown):
```unknown
Sequence.validate_axes()
```

---

## Technology focus: MIBI-TOF — spatialdata

**URL:** http://127.0.0.1:9179/en/stable/tutorials/notebooks/notebooks/examples/technology_mibitof.html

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
mibitof_zarr_path = "./mibitof.zarr"
```

Example 4 (python):
```python
import spatialdata as sd
import spatialdata_plot  # noqa: F401

mibitof_sdata = sd.read_zarr(mibitof_zarr_path)
mibitof_sdata
```

Example 5 (unknown):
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

Example 6 (unknown):
```unknown
spatialdata_plot
```

Example 7 (unknown):
```unknown
sd.SpatialData
```

Example 8 (unknown):
```unknown
mibitof_sdata.pl.render_images().pl.render_labels().pl.show()
```

Example 9 (python):
```python
import matplotlib.pyplot as plt

fig, axs = plt.subplots(ncols=3, nrows=1, figsize=(10, 4))

mibitof_sdata_subset = mibitof_sdata.filter_by_coordinate_system("point8")

mibitof_sdata_subset.pl.render_images().pl.show(ax=axs[0], title="image")

mibitof_sdata_subset.pl.render_labels().pl.show(ax=axs[1], title="labels")

mibitof_sdata_subset.pl.render_images().pl.render_labels().pl.show(ax=axs[2], title="both")

plt.tight_layout()
```

Example 10 (unknown):
```unknown
anndata.AnnData
```

Example 11 (unknown):
```unknown
SpatialData
```

Example 12 (unknown):
```unknown
mibitof_sdata["table"].to_df().head(3)
```

Example 13 (unknown):
```unknown
mibitof_sdata["table"].obs.head(3)
```

Example 14 (unknown):
```unknown
render_labels()
```

Example 15 (unknown):
```unknown
spatialdata-plot
```

Example 16 (unknown):
```unknown
mibitof_sdata.filter_by_coordinate_system("point16").pl.render_images().pl.render_labels(color="Cluster").pl.show()
```

Example 17 (unknown):
```unknown
mibitof_sdata.filter_by_coordinate_system("point16").pl.render_images().pl.render_labels(color="ASCT2").pl.show()
```

---

## Data Loaders — spatialdata

**URL:** http://127.0.0.1:9179/en/stable/api/dataloader.html

**Contents:**
- Data Loaders
- Contents
- Data Loaders#

torch.utils.data.Dataset for loading tiles from a spatialdata.SpatialData object.

By default, the dataset returns a spatialdata.SpatialData object, but when return_annotations is not None, the dataset returns a tuple containing:

the tile image, centered in the target coordinate system of the region.

a vector or scalar value from the table.

sdata (SpatialData) – The spatialdata.SpatialData object.

regions_to_images (dict[str, str]) – A mapping between regions (labels, shapes) and images. The regions’ centroids will be the tile centers, while the images will be used to get the pixel values.

regions_to_coordinate_systems (dict[str, str]) – A mapping between regions and coordinate systems. The coordinate systems are used to transform both the centroid coordinates of the regions and the images.

tile_scale (float (default: 1.0)) – This parameter is used to determine the size (width and height) of the tiles. Each tile will have size in units equal to tile_scale times the diameter of the circle that approximates (=same area) the region that defines the tile. For example, suppose the regions to be multiscale labels; this is how the tiles are created: for each tile, each label region is approximated with a circle with the same area of the label region. The tile is then created as having the width/height equal to the diameter of the circle, multiplied by tile_scale. If tile_dim_in_units is passed, tile_scale is ignored.

This parameter is used to determine the size (width and height) of the tiles. Each tile will have size in units equal to tile_scale times the diameter of the circle that approximates (=same area) the region that defines the tile.

For example, suppose the regions to be multiscale labels; this is how the tiles are created:

for each tile, each label region is approximated with a circle with the same area of the label region.

The tile is then created as having the width/height equal to the diameter of the circle, multiplied by tile_scale.

If tile_dim_in_units is passed, tile_scale is ignored.

tile_dim_in_units (float | None (default: None)) – The dimension of the requested tile in the units of the target coordinate system. This specifies the extent of the tile; this parameter is not related to the size in pixel of each returned tile. If tile_dim_in_units is passed, tile_scale is ignored.

rasterize (bool (default: False)) – If True, the images are rasterized using spatialdata.rasterize() into the target coordinate system; this applies the coordinate transformations to the data. If False, the images are queried using spatialdata.bounding_box_query() from the pixel coordinate system; this back-transforms the target tile into the pixel coordinates. If the back-transformed tile is not aligned with the pixel grid, the returned tile will correspond to the bounding box of the back-transformed tile (so that the returned tile is axis-aligned to the pixel grid).

return_annotations (str | list[str] | None (default: None)) – If not None, one or more values from the table are returned together with the image tile in a tuple. Only columns in anndata.AnnData.obs and anndata.AnnData.X can be returned. If None, it will return a SpatialData object with the table consisting of the row that annotates the region from which the tile was extracted.

table_name (str | None (default: None)) – The name of the table in the SpatialData object to be used for the annotations. Currently only a single table is supported. If you have multiple tables, you can concatenate them into a single table that annotates multiple regions.

transform (Callable[[Any], Any] | None (default: None)) – A data transformations (for instance, a normalization operation; not to be confused with a coordinate transformation) to be applied to the image and the table value. It is a Callable, with Any as return type, that takes as input the (image, table_value) tuple (when return_annotations is not None) or a Callable that takes as input the SpatialData object (when return_annotations is None).

rasterize_kwargs (Mapping[str, Any] (default: mappingproxy({}))) – Keyword arguments passed to spatialdata.rasterize() if rasterize is True. This argument can be used in particular to choose the pixel dimension of the produced image tiles; please refer to the spatialdata.rasterize() documentation for this use case.

torch.utils.data.Dataset for loading tiles from a spatialdata.SpatialData.

List of coordinate systems in the dataset.

DataFrame with the metadata of the tiles.

It contains the following columns:

instance: the name of the instance in the region.

cs: the coordinate system of the region-image pair.

region: the name of the region.

image: the name of the image.

AnnData table filtered by the region and cs present in the dataset.

Dimensions of the dataset.

List of regions in the dataset.

The original SpatialData object.

DataFrame with the index of tiles.

It contains axis coordinates of the centroids, and extent of the tiles. For example, for a 2D image, it contains the following columns:

x: the x coordinate of the centroid.

y: the y coordinate of the centroid.

extent: the extent of the tile.

minx: the minimum x coordinate of the tile.

miny: the minimum y coordinate of the tile.

maxx: the maximum x coordinate of the tile.

maxy: the maximum y coordinate of the tile.

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
SpatialData
```

Example 2 (unknown):
```unknown
ImageTilesDataset
```

Example 3 (unknown):
```unknown
ImageTilesDataset.coordinate_systems
```

Example 4 (unknown):
```unknown
ImageTilesDataset.dataset_index
```

Example 5 (unknown):
```unknown
ImageTilesDataset.dataset_table
```

Example 6 (unknown):
```unknown
ImageTilesDataset.dims
```

Example 7 (unknown):
```unknown
ImageTilesDataset.regions
```

Example 8 (unknown):
```unknown
ImageTilesDataset.sdata
```

Example 9 (unknown):
```unknown
ImageTilesDataset.tiles_coords
```

Example 10 (unknown):
```unknown
torch.utils.data.Dataset
```

Example 11 (unknown):
```unknown
spatialdata.SpatialData
```

Example 12 (unknown):
```unknown
spatialdata.SpatialData
```

Example 13 (unknown):
```unknown
return_annotations
```

Example 14 (unknown):
```unknown
SpatialData
```

Example 15 (unknown):
```unknown
spatialdata.SpatialData
```

Example 16 (unknown):
```unknown
tile_dim_in_units
```

Example 17 (unknown):
```unknown
tile_dim_in_units
```

Example 18 (unknown):
```unknown
spatialdata.rasterize()
```

Example 19 (unknown):
```unknown
spatialdata.bounding_box_query()
```

Example 20 (unknown):
```unknown
anndata.AnnData.obs
```

Example 21 (unknown):
```unknown
anndata.AnnData.X
```

Example 22 (unknown):
```unknown
SpatialData
```

Example 23 (unknown):
```unknown
SpatialData
```

Example 24 (unknown):
```unknown
return_annotations
```

Example 25 (unknown):
```unknown
SpatialData
```

Example 26 (unknown):
```unknown
return_annotations
```

Example 27 (unknown):
```unknown
mappingproxy({})
```

Example 28 (unknown):
```unknown
spatialdata.rasterize()
```

Example 29 (unknown):
```unknown
spatialdata.rasterize()
```

Example 30 (unknown):
```unknown
torch.utils.data.Dataset
```

Example 31 (unknown):
```unknown
spatialdata.SpatialData
```

Example 32 (unknown):
```unknown
ImageTilesDataset
```

Example 33 (unknown):
```unknown
ImageTilesDataset.coordinate_systems
```

Example 34 (unknown):
```unknown
ImageTilesDataset.dataset_index
```

Example 35 (unknown):
```unknown
ImageTilesDataset.dataset_table
```

Example 36 (unknown):
```unknown
ImageTilesDataset.dims
```

Example 37 (unknown):
```unknown
ImageTilesDataset.regions
```

Example 38 (unknown):
```unknown
ImageTilesDataset.sdata
```

Example 39 (unknown):
```unknown
ImageTilesDataset.tiles_coords
```

---

## Transformations utils — spatialdata

**URL:** http://127.0.0.1:9179/en/stable/api/transformations_utils.html

**Contents:**
- Transformations utils
- Contents
- Transformations utils#

Get the transformation/s of an element.

element (DataArray | DataTree | GeoDataFrame | DataFrame) – The element.

to_coordinate_system (str | None (default: None)) – The coordinate system to which the transformation should be returned. If None and get_all=False returns the transformation from the ‘global’ coordinate system (default system). If None and get_all=True returns all transformations.

The coordinate system to which the transformation should be returned.

If None and get_all=False returns the transformation from the ‘global’ coordinate system (default system).

If None and get_all=True returns all transformations.

get_all (bool (default: False)) – If True, all transformations are returned. If True, to_coordinate_system needs to be None.

BaseTransformation | dict[str, BaseTransformation]

: The transformation, if to_coordinate_system is not None, otherwise a dictionary of transformations to all the coordinate systems.

: The transformation, if to_coordinate_system is not None, otherwise a dictionary of transformations to all the coordinate systems.

Set a transformation/s to an element, in-memory or to disk.

element (DataArray | DataTree | GeoDataFrame | DataFrame) – The element to set the transformation/s to.

transformation (BaseTransformation | dict[str, BaseTransformation]) – The transformation/s to set.

to_coordinate_system (str | None (default: None)) – The coordinate system to set the transformation/s to. If None and set_all=False sets the transformation to the ‘global’ coordinate system (default system). If None and set_all=True sets all transformations.

The coordinate system to set the transformation/s to.

If None and set_all=False sets the transformation to the ‘global’ coordinate system (default system).

If None and set_all=True sets all transformations.

set_all (bool (default: False)) – If True, all transformations are set. If False, only the transformation to the specified coordinate system is set. If True, to_coordinate_system needs to be None.

write_to_sdata (SpatialData | None (default: None)) – The SpatialData object to set the transformation/s to. If None, the transformation/s are set in-memory. If not None, the element needs to belong to the SpatialData object, and the SpatialData object needs to be backed.

Remove a transformation/s from an element, in-memory or from disk.

element (DataArray | DataTree | GeoDataFrame | DataFrame) – The element to remove the transformation/s from.

to_coordinate_system (str | None (default: None)) – The coordinate system to remove the transformation/s from. If None, all transformations are removed. If None and remove_all=False removes the transformation from the ‘global’ coordinate system(default system). If None and remove_all=True removes all transformations.

The coordinate system to remove the transformation/s from. If None, all transformations are removed.

If None and remove_all=True removes all transformations.

remove_all (bool (default: False)) – If True, all transformations are removed. If True, to_coordinate_system needs to be None.

write_to_sdata (SpatialData | None (default: None)) – The SpatialData object to remove the transformation/s from. If None, the transformation/s are removed in-memory. If not None, the element needs to belong to the SpatialData object, and the SpatialData object needs to be backed.

Get the transformation to map a coordinate system (intrinsic or extrinsic) to another one.

source_coordinate_system (DataArray | DataTree | GeoDataFrame | DataFrame | str) – The source coordinate system. Can be a SpatialElement (intrinsic coordinate system) or a string (extrinsic coordinate system).

target_coordinate_system (DataArray | DataTree | GeoDataFrame | DataFrame | str) – The target coordinate system. Can be a SpatialElement (intrinsic coordinate system) or a string (extrinsic coordinate system).

shortest_path (bool (default: True)) – Whether to return the shortest paths when multiple paths are found between the coordinate systems and a single shortest path is found. If False, an error is raised when multiple paths exist. The same error is raised if True, but multiple paths of the same shortest lenghts are found.

: The transformation to map the source coordinate system to the target coordinate system.

: The transformation to map the source coordinate system to the target coordinate system.

Get a similarity transformation between two lists of (n >= 3) landmarks.

Note that landmarks are assumed to be in the same space.

references_coords (GeoDataFrame | DataFrame) – landmarks annotating the reference element. Must be a valid element describing points or circles.

moving_coords (GeoDataFrame | DataFrame) – landmarks annotating the moving element. Must be a valid element describing points or circles.

: The Affine transformation that maps the moving element to the reference element.

: The Affine transformation that maps the moving element to the reference element.

If you save the landmark points using napari_spatialdata, they will be alredy saved as circles. Here is an example on how to call this function on two sets of numpy arrays describing x, y coordinates. >>> import numpy as np >>> from spatialdata.models import PointsModel >>> from spatialdata.transformations import get_transformation_between_landmarks >>> points_moving = np.array([[0, 0], [1, 1], [2, 2]]) >>> points_reference = np.array([[0, 0], [10, 10], [20, 20]]) >>> moving_coords = PointsModel(points_moving) >>> references_coords = PointsModel(points_reference) >>> transformation = get_transformation_between_landmarks(references_coords, moving_coords)

Maps a moving object into a reference object using two lists of (n >= 3) landmarks.

This returns the transformations that enable this mapping and optionally saves them, to map to a new shared coordinate system.

references_coords (GeoDataFrame | DataFrame) – landmarks annotating the reference element. Must be a valid element describing points or circles.

moving_coords (GeoDataFrame | DataFrame) – landmarks annotating the moving element. Must be a valid element describing points or circles.

reference_element (DataArray | DataTree | GeoDataFrame | DataFrame) – the reference element.

moving_element (DataArray | DataTree | GeoDataFrame | DataFrame) – the moving element.

reference_coordinate_system (str (default: 'global')) – the coordinate system of the reference element that have been used to annotate the landmarks.

moving_coordinate_system (str (default: 'global')) – the coordinate system of the moving element that have been used to annotate the landmarks.

new_coordinate_system (str | None (default: None)) – If provided, both elements will be mapped to this new coordinate system with the new transformations just computed.

write_to_sdata (SpatialData | None (default: None)) – If provided, the transformations will be saved to disk in the specified SpatialData object. The SpatialData object must be backed and must contain both the reference and moving elements.

: A similarity transformation that maps the moving element to the same coordinate of reference element in the coordinate system specified by reference_coordinate_system.

: A similarity transformation that maps the moving element to the same coordinate of reference element in the coordinate system specified by reference_coordinate_system.

Remove (inplace) all transformations to a specific coordinate system from all the elements of a SpatialData object.

sdata (SpatialData) – The SpatialData object.

coordinate_system (str) – The coordinate system to remove the transformations from.

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
SpatialData
```

Example 2 (unknown):
```unknown
get_transformation()
```

Example 3 (unknown):
```unknown
set_transformation()
```

Example 4 (unknown):
```unknown
remove_transformation()
```

Example 5 (unknown):
```unknown
get_transformation_between_coordinate_systems()
```

Example 6 (unknown):
```unknown
get_transformation_between_landmarks()
```

Example 7 (unknown):
```unknown
align_elements_using_landmarks()
```

Example 8 (unknown):
```unknown
remove_transformations_to_coordinate_system()
```

Example 9 (unknown):
```unknown
GeoDataFrame
```

Example 10 (unknown):
```unknown
get_all=False
```

Example 11 (unknown):
```unknown
get_all=True
```

Example 12 (unknown):
```unknown
to_coordinate_system
```

Example 13 (unknown):
```unknown
BaseTransformation
```

Example 14 (unknown):
```unknown
BaseTransformation
```

Example 15 (unknown):
```unknown
to_coordinate_system
```

Example 16 (unknown):
```unknown
GeoDataFrame
```

Example 17 (unknown):
```unknown
BaseTransformation
```

Example 18 (unknown):
```unknown
BaseTransformation
```

Example 19 (unknown):
```unknown
set_all=False
```

Example 20 (unknown):
```unknown
set_all=True
```

Example 21 (unknown):
```unknown
to_coordinate_system
```

Example 22 (unknown):
```unknown
SpatialData
```

Example 23 (unknown):
```unknown
GeoDataFrame
```

Example 24 (unknown):
```unknown
remove_all=False
```

Example 25 (unknown):
```unknown
remove_all=True
```

Example 26 (unknown):
```unknown
to_coordinate_system
```

Example 27 (unknown):
```unknown
SpatialData
```

Example 28 (unknown):
```unknown
GeoDataFrame
```

Example 29 (unknown):
```unknown
GeoDataFrame
```

Example 30 (unknown):
```unknown
BaseTransformation
```

Example 31 (unknown):
```unknown
GeoDataFrame
```

Example 32 (unknown):
```unknown
GeoDataFrame
```

Example 33 (unknown):
```unknown
GeoDataFrame
```

Example 34 (unknown):
```unknown
GeoDataFrame
```

Example 35 (unknown):
```unknown
GeoDataFrame
```

Example 36 (unknown):
```unknown
GeoDataFrame
```

Example 37 (unknown):
```unknown
SpatialData
```

Example 38 (unknown):
```unknown
BaseTransformation
```

Example 39 (unknown):
```unknown
SpatialData
```

Example 40 (unknown):
```unknown
get_transformation()
```

Example 41 (unknown):
```unknown
set_transformation()
```

Example 42 (unknown):
```unknown
remove_transformation()
```

Example 43 (unknown):
```unknown
get_transformation_between_coordinate_systems()
```

Example 44 (unknown):
```unknown
get_transformation_between_landmarks()
```

Example 45 (unknown):
```unknown
align_elements_using_landmarks()
```

Example 46 (unknown):
```unknown
remove_transformations_to_coordinate_system()
```

---

## Intro to SpatialData — spatialdata

**URL:** http://127.0.0.1:9179/en_latest_tutorials_notebooks_notebooks_examples_intro.html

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
- Spatial Querying and Subsetting#
  - Saving SpatialData Objects#
  - Saving new elements#
- Next Steps#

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
spatialdata-plot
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

Example 11 (unknown):
```unknown
SpatialElement
```

Example 12 (unknown):
```unknown
SpatialElements
```

Example 13 (unknown):
```unknown
SpatialElements
```

Example 14 (python):
```python
import spatialdata as sd
import spatialdata_plot  # noqa: F401
```

Example 15 (unknown):
```unknown
SpatialData
```

Example 16 (unknown):
```unknown
SpatialData
```

Example 17 (unknown):
```unknown
spatialdata-io
```

Example 18 (unknown):
```unknown
SpatialData
```

Example 19 (unknown):
```unknown
spatialdata
```

Example 20 (unknown):
```unknown
SpatialData
```

Example 21 (unknown):
```unknown
SpatialData
```

Example 22 (unknown):
```unknown
data_path = "mouse_liver.zarr"
sdata = sd.read_zarr(data_path)
sdata
```

Example 23 (unknown):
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

Example 24 (unknown):
```unknown
SpatialData
```

Example 25 (unknown):
```unknown
xarray.DataArray
```

Example 26 (unknown):
```unknown
xarray.DataTree
```

Example 27 (unknown):
```unknown
xarray.DataArray
```

Example 28 (unknown):
```unknown
xarray.DataTree
```

Example 29 (unknown):
```unknown
dask.DataFrame
```

Example 30 (unknown):
```unknown
pandas.DataFrame
```

Example 31 (unknown):
```unknown
geopandas.GeoDataFrame
```

Example 32 (unknown):
```unknown
anndata.AnnData
```

Example 33 (unknown):
```unknown
xarray.DataArray
```

Example 34 (unknown):
```unknown
xarray.DataTree
```

Example 35 (unknown):
```unknown
sdata["raw_image"]
```

Example 36 (unknown):
```unknown
<xarray.DatasetView> Size: 0B
Dimensions:  ()
Data variables:
    *empty*
```

Example 37 (python):
```python
<xarray.DatasetView> Size: 83MB
Dimensions:  (c: 1, y: 6432, x: 6432)
Coordinates:
  * c        (c) int64 8B 0
  * y        (y) float64 51kB 0.5 1.5 2.5 3.5 ... 6.43e+03 6.43e+03 6.432e+03
  * x        (x) float64 51kB 0.5 1.5 2.5 3.5 ... 6.43e+03 6.43e+03 6.432e+03
Data variables:
    image    (c, y, x) uint16 83MB dask.array<chunksize=(1, 256, 256), meta=np.ndarray>
```

Example 38 (unknown):
```unknown
array([5.0000e-01, 1.5000e+00, 2.5000e+00, ..., 6.4295e+03, 6.4305e+03,
       6.4315e+03])
```

Example 39 (unknown):
```unknown
array([5.0000e-01, 1.5000e+00, 2.5000e+00, ..., 6.4295e+03, 6.4305e+03,
       6.4315e+03])
```

Example 40 (python):
```python
<xarray.DatasetView> Size: 5MB
Dimensions:  (c: 1, y: 1608, x: 1608)
Coordinates:
  * c        (c) int64 8B 0
  * y        (y) float64 13kB 2.0 6.0 10.0 14.0 ... 6.422e+03 6.426e+03 6.43e+03
  * x        (x) float64 13kB 2.0 6.0 10.0 14.0 ... 6.422e+03 6.426e+03 6.43e+03
Data variables:
    image    (c, y, x) uint16 5MB dask.array<chunksize=(1, 256, 256), meta=np.ndarray>
```

Example 41 (unknown):
```unknown
array([2.000e+00, 6.000e+00, 1.000e+01, ..., 6.422e+03, 6.426e+03, 6.430e+03])
```

Example 42 (unknown):
```unknown
array([2.000e+00, 6.000e+00, 1.000e+01, ..., 6.422e+03, 6.426e+03, 6.430e+03])
```

Example 43 (unknown):
```unknown
get_pyramid_levels
```

Example 44 (unknown):
```unknown
sd.get_pyramid_levels(sdata["raw_image"], n=0)
```

Example 45 (unknown):
```unknown
<xarray.DataArray 'image' (c: 1, y: 6432, x: 6432)> Size: 83MB
dask.array<from-zarr, shape=(1, 6432, 6432), dtype=uint16, chunksize=(1, 256, 256), chunktype=numpy.ndarray>
Coordinates:
  * c        (c) int64 8B 0
  * y        (y) float64 51kB 0.5 1.5 2.5 3.5 ... 6.43e+03 6.43e+03 6.432e+03
  * x        (x) float64 51kB 0.5 1.5 2.5 3.5 ... 6.43e+03 6.43e+03 6.432e+03
Attributes:
    transform:  {'global': Identity }
```

Example 46 (unknown):
```unknown
array([5.0000e-01, 1.5000e+00, 2.5000e+00, ..., 6.4295e+03, 6.4305e+03,
       6.4315e+03])
```

Example 47 (unknown):
```unknown
array([5.0000e-01, 1.5000e+00, 2.5000e+00, ..., 6.4295e+03, 6.4305e+03,
       6.4315e+03])
```

Example 48 (unknown):
```unknown
PandasIndex(Index([0], dtype='int64', name='c'))
```

Example 49 (unknown):
```unknown
PandasIndex(Index([   0.5,    1.5,    2.5,    3.5,    4.5,    5.5,    6.5,    7.5,    8.5,
          9.5,
       ...
       6422.5, 6423.5, 6424.5, 6425.5, 6426.5, 6427.5, 6428.5, 6429.5, 6430.5,
       6431.5],
      dtype='float64', name='y', length=6432))
```

Example 50 (unknown):
```unknown
PandasIndex(Index([   0.5,    1.5,    2.5,    3.5,    4.5,    5.5,    6.5,    7.5,    8.5,
          9.5,
       ...
       6422.5, 6423.5, 6424.5, 6425.5, 6426.5, 6427.5, 6428.5, 6429.5, 6430.5,
       6431.5],
      dtype='float64', name='x', length=6432))
```

Example 51 (unknown):
```unknown
SpatialData
```

Example 52 (unknown):
```unknown
sd.models.get_axes_names(sdata["raw_image"])
```

Example 53 (unknown):
```unknown
('c', 'y', 'x')
```

Example 54 (unknown):
```unknown
sd.models.get_channel_names(sdata["raw_image"])
```

Example 55 (python):
```python
[np.int64(0)]
```

Example 56 (unknown):
```unknown
spatialdata-plot
```

Example 57 (unknown):
```unknown
sdata.pl.render_images("raw_image", cmap="gray").pl.show()
```

Example 58 (unknown):
```unknown
dask.DataFrame
```

Example 59 (unknown):
```unknown
pandas.DataFrame
```

Example 60 (unknown):
```unknown
rasterize()
```

Example 61 (unknown):
```unknown
sdata["transcripts"]
```

Example 62 (unknown):
```unknown
dask.DataFrame
```

Example 63 (unknown):
```unknown
pandas.DataFrame
```

Example 64 (unknown):
```unknown
sdata["transcripts"].compute()
```

Example 65 (unknown):
```unknown
sdata.pl.render_points("transcripts").pl.show()
```

Example 66 (python):
```python
INFO     Using 'datashader' backend with 'None' as reduction method to speed up plotting. Depending on the         
         reduction method, the value range of the plot might change. Set method to 'matplotlib' do disable this    
         behaviour.
```

Example 67 (unknown):
```unknown
sdata.pl.render_points("transcripts", color="gene", groups="Vwf", palette="red").pl.show()
```

Example 68 (unknown):
```unknown
geopandas.GeoDataFrame
```

Example 69 (unknown):
```unknown
geopandas.GeoDataFrame
```

Example 70 (unknown):
```unknown
sdata["nucleus_boundaries"]
```

Example 71 (unknown):
```unknown
sdata.pl.render_shapes("nucleus_boundaries").pl.show()
```

Example 72 (unknown):
```unknown
anndata.AnnData
```

Example 73 (unknown):
```unknown
sdata['table']
```

Example 74 (unknown):
```unknown
sdata["table"]
```

Example 75 (unknown):
```unknown
AnnData object with n_obs × n_vars = 3375 × 99
    obs: 'cell_ID', 'fov_labels', 'annotation'
    uns: 'annotation_colors', 'spatialdata_attrs'
    obsm: 'spatial'
```

Example 76 (unknown):
```unknown
sdata.pl.render_shapes("nucleus_boundaries", color="Hal").pl.show()
```

Example 77 (unknown):
```unknown
sdata.pl.render_shapes("nucleus_boundaries", color="annotation").pl.show()
```

Example 78 (unknown):
```unknown
(
    sdata.pl.render_shapes(
        "nucleus_boundaries",
        color="annotation",
        outline_alpha=1.0,
        outline_width=0.5,
    )
    .pl.render_points(
        "transcripts",
        color="gene",
        groups="Vwf",
        palette="cyan",
    )
    .pl.render_points(
        "transcripts",
        color="gene",
        groups="Clec4f",
        palette="magenta",
    )
    .pl.show(figsize=(8, 8))
)
```

Example 79 (unknown):
```unknown
SpatialData
```

Example 80 (unknown):
```unknown
sd.get_extent(sdata)
```

Example 81 (python):
```python
{'y': (np.float64(0.0), np.float64(6432.0)),
 'x': (np.float64(0.0), np.float64(6432.0))}
```

Example 82 (unknown):
```unknown
crop_sdata1 = sd.bounding_box_query(
    sdata, axes=("y", "x"), min_coordinate=[1000, 1000], max_coordinate=[2000, 2000], target_coordinate_system="global"
)
crop_sdata1
```

Example 83 (unknown):
```unknown
SpatialData object
├── Images
│     └── 'raw_image': DataTree[cyx] (1, 1000, 1000), (1, 250, 250)
├── Labels
│     └── 'segmentation_mask': DataArray[yx] (1000, 1000)
├── Points
│     └── 'transcripts': DataFrame with shape: (<Delayed>, 3) (2D points)
├── Shapes
│     └── 'nucleus_boundaries': GeoDataFrame shape: (96, 1) (2D shapes)
└── Tables
      └── 'table': AnnData (96, 99)
with coordinate systems:
    ▸ 'global', with elements:
        raw_image (Images), segmentation_mask (Labels), transcripts (Points), nucleus_boundaries (Shapes)
```

Example 84 (unknown):
```unknown
crop_sdata1.pl.render_shapes("nucleus_boundaries", color="annotation").pl.show()
```

Example 85 (unknown):
```unknown
shapely.Polygon
```

Example 86 (python):
```python
from shapely import Polygon

polygon = Polygon([(1000, 1000), (1500, 1000), (2000, 1500), (1500, 2000)])
crop_sdata2 = sd.polygon_query(sdata, polygon, target_coordinate_system="global")
crop_sdata2
```

Example 87 (unknown):
```unknown
SpatialData object
├── Images
│     └── 'raw_image': DataTree[cyx] (1, 1000, 1000), (1, 250, 250)
├── Labels
│     └── 'segmentation_mask': DataArray[yx] (1000, 1000)
├── Points
│     └── 'transcripts': DataFrame with shape: (<Delayed>, 3) (2D points)
├── Shapes
│     └── 'nucleus_boundaries': GeoDataFrame shape: (45, 1) (2D shapes)
└── Tables
      └── 'table': AnnData (45, 99)
with coordinate systems:
    ▸ 'global', with elements:
        raw_image (Images), segmentation_mask (Labels), transcripts (Points), nucleus_boundaries (Shapes)
```

Example 88 (unknown):
```unknown
crop_sdata2.pl.render_shapes("nucleus_boundaries", color="annotation").pl.show()
```

Example 89 (unknown):
```unknown
SpatialData
```

Example 90 (unknown):
```unknown
SpatialData
```

Example 91 (unknown):
```unknown
SpatialData
```

Example 92 (python):
```python
from pathlib import Path
from tempfile import TemporaryDirectory

tmpdir = TemporaryDirectory()
crop_sdata2.write(Path(tmpdir.name) / "crop.zarr")
```

Example 93 (python):
```python
INFO     The SpatialData object is not self-contained (i.e. it contains some elements that are Dask-backed from    
         locations outside /tmp/tmppc7yy78v/crop.zarr). Please see the documentation of `is_self_contained()` to   
         understand the implications of working with SpatialData objects that are not self-contained.              
INFO     The Zarr backing store has been changed from None the new file path: /tmp/tmppc7yy78v/crop.zarr
```

Example 94 (unknown):
```unknown
SpatialData
```

Example 95 (unknown):
```unknown
cell_types = sd.get_values("annotation", crop_sdata2["table"])["annotation"]
```

Example 96 (unknown):
```unknown
crop_sdata2["cholangiocytes"] = crop_sdata2["nucleus_boundaries"][cell_types == "Cholangiocytes"]
```

Example 97 (unknown):
```unknown
crop_sdata2.pl.render_shapes("cholangiocytes").pl.show()
```

Example 98 (unknown):
```unknown
crop_sdata2.write_element()
```

Example 99 (unknown):
```unknown
crop_sdata2.write_element("cholangiocytes")
```

Example 100 (unknown):
```unknown
tmpdir.cleanup()
```

Example 101 (unknown):
```unknown
SpatialData
```

Example 102 (unknown):
```unknown
SpatialData
```

Example 103 (unknown):
```unknown
SpatialData
```

Example 104 (unknown):
```unknown
SpatialData
```

---

## API — spatialdata-plot

**URL:** http://127.0.0.1:9179/projects_plot_en_stable_api.html

**Contents:**
- API
- API#

spatialdata-plot: rich static plotting from SpatialData objects

© Copyright 2025, scverse..

---

## Models utils — spatialdata

**URL:** http://127.0.0.1:9179/en/stable/api/models_utils.html

**Contents:**
- Models utils
- Contents
- Models utils#

Get the model for the given element.

e (DataArray | DataTree | GeoDataFrame | DataFrame) – The element.

type[Image2DModel] | type[Image3DModel] | type[Labels2DModel] | type[Labels3DModel] | type[PointsModel] | type[ShapesModel] | type[TableModel]

: The SpatialData model.

: The SpatialData model.

Represent a PEP 604 union type

Get the dimensions of a SpatialElement.

e (DataArray | DataTree | GeoDataFrame | DataFrame) – SpatialElement

: Dimensions of the SpatialElement (e.g. (“z”, “y”, “x”))

: Dimensions of the SpatialElement (e.g. (“z”, “y”, “x”))

Get the spatial axes of interest.

axes (tuple[str, ...]) – Should be a subset of [‘x’, ‘y’, ‘z’, ‘c’]

: The spatial axes, i.e. the input axes but without ‘c’

: The spatial axes, i.e. the input axes but without ‘c’

Convert a GeoDataFrame which represents 2D or 3D points to a Dask DataFrame that passes the schema validation.

gdf (GeoDataFrame) – GeoDataFrame with a geometry column that contains 2D or 3D points.

: The Dask DataFrame converted from the GeoDataFrame. The Dask DataFrame passes the schema validation.

: The Dask DataFrame converted from the GeoDataFrame. The Dask DataFrame passes the schema validation.

The returned Dask DataFrame gets the ‘x’ and ‘y’ columns from the geometry column, and eventually the ‘z’ column (and the rest of the columns), from the remaining columns of the GeoDataFrame.

Convert a Dask DataFrame to a GeoDataFrame.

points (DataFrame) – Dask DataFrame with columns “x” and “y”. Eventually, it can contain a column “z” that will be not included in the geometry column.

: The GeoDataFrame with the geometry column constructed from the “x” and “y” columns and, if present, the rest of the columns.

: The GeoDataFrame with the geometry column constructed from the “x” and “y” columns and, if present, the rest of the columns.

The “z” column is not included in the geometry column because it is not supported by GeoPandas. The resulting GeoDataFrame does not currenlty passes the validation of the SpatialData models. In fact currently points need to be saved as a Dask DataFrame. We will be restructuring the models to allow for GeoDataFrames soon.

Get channels from data for an image element (both single and multiscale).

data (Any) – data to get channels from

For multiscale images, the channels are validated to be consistent across scales.

Set the channel names for a image SpatialElement in the SpatialData object.

element (DataArray | DataTree) – The image SpatialElement or parsed ImageModel.

channel_names (str | list[str]) – The channel names to be assigned to the c dimension of the image SpatialElement.

: The image SpatialElement or parsed ImageModel with the channel names set to the c dimension.

: The image SpatialElement or parsed ImageModel with the channel names set to the c dimension.

Force the geometries of a shapes object GeoDataFrame to be 2D by modifying the geometries in place.

Geopandas introduced a method called force_2d() to drop the z dimension. Unfortunately, this feature, as of geopandas == 0.14.3, is still not released. Similarly, the recently released shapely >= 2.0.3 implemented force_2d(), but currently there are installation errors.

A similar function has been developed in When .force_2d()

gdf (GeoDataFrame) – GeoDataFrame with 2D or 3D geometries

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
SpatialData
```

Example 2 (unknown):
```unknown
get_model()
```

Example 3 (unknown):
```unknown
SpatialElement
```

Example 4 (unknown):
```unknown
get_axes_names()
```

Example 5 (unknown):
```unknown
get_spatial_axes()
```

Example 6 (unknown):
```unknown
points_geopandas_to_dask_dataframe()
```

Example 7 (unknown):
```unknown
points_dask_dataframe_to_geopandas()
```

Example 8 (unknown):
```unknown
get_channel_names()
```

Example 9 (unknown):
```unknown
set_channel_names()
```

Example 10 (unknown):
```unknown
GeoDataFrame
```

Example 11 (unknown):
```unknown
Image2DModel
```

Example 12 (unknown):
```unknown
Image3DModel
```

Example 13 (unknown):
```unknown
Labels2DModel
```

Example 14 (unknown):
```unknown
Labels3DModel
```

Example 15 (unknown):
```unknown
PointsModel
```

Example 16 (unknown):
```unknown
ShapesModel
```

Example 17 (unknown):
```unknown
GeoDataFrame
```

Example 18 (unknown):
```unknown
GeoDataFrame
```

Example 19 (unknown):
```unknown
GeoDataFrame
```

Example 20 (unknown):
```unknown
SpatialElement
```

Example 21 (unknown):
```unknown
SpatialData
```

Example 22 (unknown):
```unknown
SpatialElement
```

Example 23 (unknown):
```unknown
SpatialElement
```

Example 24 (unknown):
```unknown
SpatialElement
```

Example 25 (unknown):
```unknown
.force_2d()
```

Example 26 (unknown):
```unknown
GeoDataFrame
```

Example 27 (unknown):
```unknown
get_model()
```

Example 28 (unknown):
```unknown
SpatialElement
```

Example 29 (unknown):
```unknown
get_axes_names()
```

Example 30 (unknown):
```unknown
get_spatial_axes()
```

Example 31 (unknown):
```unknown
points_geopandas_to_dask_dataframe()
```

Example 32 (unknown):
```unknown
points_dask_dataframe_to_geopandas()
```

Example 33 (unknown):
```unknown
get_channel_names()
```

Example 34 (unknown):
```unknown
set_channel_names()
```

---

## Operations — spatialdata

**URL:** http://127.0.0.1:9179/en/stable/api/operations.html

**Contents:**
- Operations
- Contents
- Operations#

Operations on SpatialData objects.

Query a SpatialData object or SpatialElement within a bounding box.

This function can also be accessed as a method of a SpatialData object, via sdata.query.bounding_box(...), without specifying element.

element (DataArray | DataTree | GeoDataFrame | DataFrame | SpatialData) – The SpatialElement or SpatialData object to query.

axes (tuple[str, ...]) – The axes min_coordinate and max_coordinate refer to.

min_coordinate (list[int | float] | ndarray[tuple[Any, ...], dtype[floating[Any]]]) – The upper left hand corners of the bounding boxes (i.e., minimum coordinates along all dimensions). Shape: (n_boxes, n_axes) or (n_axes,) for a single box.

max_coordinate (list[int | float] | ndarray[tuple[Any, ...], dtype[floating[Any]]]) – The lower right hand corners of the bounding boxes (i.e., the maximum coordinates along all dimensions). Shape: (n_boxes, n_axes)

target_coordinate_system (str) – The coordinate system the bounding box is defined in.

filter_table (bool (default: True)) – If True, the table is filtered to only contain rows that are annotating regions contained within the bounding box.

return_request_only (bool (default: False)) – If True, the function returns the bounding box coordinates in the target coordinate system. Only valid with DataArray and DataTree elements.

DataArray | DataTree | GeoDataFrame | DataFrame | SpatialData | None

: The SpatialData object or SpatialElement containing the requested data. Eventual empty Elements are omitted by the SpatialData object.

: The SpatialData object or SpatialElement containing the requested data. Eventual empty Elements are omitted by the SpatialData object.

If the object has points element, depending on the number of points, it MAY suffer from performance issues. Please consider filtering the object before calling this function by calling the subset() method of SpatialData.

Query a SpatialData object or a SpatialElement by a polygon or multipolygon.

This function can also be accessed as a method of a SpatialData object, via sdata.query.polygon(...), without specifying element.

element (DataArray | DataTree | GeoDataFrame | DataFrame | SpatialData) – The SpatialElement or SpatialData object to query.

polygon (Polygon | MultiPolygon) – The polygon/multipolygon to query by.

target_coordinate_system (str) – The coordinate system of the polygon/multipolygon.

filter_table (bool (default: True)) – Specifies whether to filter the tables to only include tables that annotate elements in the retrieved SpatialData object of the query.

clip (bool (default: False)) – If True, the shapes are clipped to the polygon. This behavior is implemented only when querying polygons/multipolygons or circles, and it is ignored for other types of elements (images, labels, points). Importantly, when clipping is enabled, the circles will be converted to polygons before the clipping. This may affect downstream operations that rely on the circle radius or on performance, so it is recommended to disable clipping when querying circles or when querying a SpatialData object that contains circles.

DataArray | DataTree | GeoDataFrame | DataFrame | SpatialData | None

: The queried SpatialData object or SpatialElement containing the requested data. Eventual empty Elements are omitted by the SpatialData object.

: The queried SpatialData object or SpatialElement containing the requested data. Eventual empty Elements are omitted by the SpatialData object.

Here is an example for multipolygon use case. If you have a sequence of polygons/multipolygons, in particular a GeoDataFrame, and you want to query the data that belongs to any one of these shapes, you can call this function to the multipolygon obtained by merging all the polygons. To merge you can use a unary union.

Get the values from the element, from any location: df columns, obs or var columns (table).

value_key (str | list[str]) – Name of the column/channel name to get the values from

element (DataArray | DataTree | GeoDataFrame | DataFrame | AnnData | None (default: None)) – SpatialElement object or AnnData table; either element or (sdata, element_name) must be provided

sdata (SpatialData | None (default: None)) – SpatialData object; either element or (sdata, element_name) must be provided

element_name (str | None (default: None)) – Name of the element; either element or (sdata, element_name) must be provided. In case of element being an AnnData table, element_name can also be provided to subset the AnnData table to only include those rows annotating the element_name.

table_name (str | None (default: None)) – Name of the table to get the values from.

table_layer (str | None (default: None)) – Layer of the table to get the values from. If None, the values are taken from X.

return_obsm_as_is (bool (default: False)) – In case the value is in obsm the value of the key can be returned as is if return_obsm_as_is is True, otherwise creates a dataframe and returns it.

DataFrame | ndarray[tuple[Any, ...], dtype[floating[Any]]]

: DataFrame with the values requested.

: DataFrame with the values requested.

The index of the returned dataframe is the instance_key of the table for the specified element.

If the element is a labels, the eventual background (0) is not included in the dataframe of returned values.

Get the instances (index values) of the SpatialElement.

element (DataArray | DataTree | GeoDataFrame | DataFrame) – The SpatialElement.

return_background (bool (default: False)) – If True, the background label (0) is included in the output.

: pd.Series with the instances (index values) of the SpatialElement.

: pd.Series with the instances (index values) of the SpatialElement.

Get the extent (bounding box) of a SpatialData object or a SpatialElement.

e (SpatialData | DataArray | DataTree | GeoDataFrame | DataFrame) – The SpatialData object or SpatialElement to compute the extent of.

dict[str, tuple[float, float]]

: The bounding box description. min_coordinateThe minimum coordinate of the bounding box. max_coordinateThe maximum coordinate of the bounding box. axesThe names of the dimensions of the bounding box. exactWhether the extent is computed exactly or not. If True, the extent is computed exactly. If False, an approximation faster to compute is given. The approximation is guaranteed to contain all the data, see notes for details. has_imagesIf True, images are included in the computation of the extent. has_labelsIf True, labels are included in the computation of the extent. has_pointsIf True, points are included in the computation of the extent. has_shapesIf True, shapes are included in the computation of the extent. elementsIf not None, only the elements with the given names are included in the computation of the extent.

: The bounding box description.

The minimum coordinate of the bounding box.

The maximum coordinate of the bounding box.

The names of the dimensions of the bounding box.

Whether the extent is computed exactly or not.

If True, the extent is computed exactly.

If False, an approximation faster to compute is given.

The approximation is guaranteed to contain all the data, see notes for details.

If True, images are included in the computation of the extent.

If True, labels are included in the computation of the extent.

If True, points are included in the computation of the extent.

If True, shapes are included in the computation of the extent.

If not None, only the elements with the given names are included in the computation of the extent.

The extent of a SpatialData object is the extent of the union of the extents of all its elements. The extent of a SpatialElement is the extent of the element in the coordinate system specified by the argument coordinate_system.

If exact is False, first the extent of the SpatialElement before any transformation is computed. Then, the extent is transformed to the target coordinate system. This is faster than computing the extent after the transformation, since the transformation is applied to extent of the untransformed data, as opposed to transforming the data and then computing the extent.

The exact and approximate extent are the same if the transformation does not contain any rotation or shear, or in the case in which the transformation is affine but all the corners of the extent of the untransformed data (bounding box corners) are part of the dataset itself. Note that this is always the case for raster data.

An extreme case is a dataset composed of the two points (0, 0) and (1, 1), rotated anticlockwise by 45 degrees. The exact extent is the bounding box [minx, miny, maxx, maxy] = [0, 0, 0, 1.414], while the approximate extent is the box [minx, miny, maxx, maxy] = [-0.707, 0, 0.707, 1.414].

Get the centroids of the geometries contained in a SpatialElement, as a new Points element.

e (DataArray | DataTree | GeoDataFrame | DataFrame) – The SpatialElement. Only points, shapes (circles, polygons and multipolygons) and labels are supported.

coordinate_system (str (default: 'global')) – The coordinate system in which the centroids are computed.

return_background (bool (default: False)) – If True, the centroid of the background label (0) is included in the output.

Join SpatialElement(s) and table together in SQL like manner.

The function allows the user to perform SQL like joins of SpatialElements and a table. The elements are not returned together in one dataframe-like structure, but instead filtered elements are returned. To determine matches, for the SpatialElement the index is used and for the table the region key column and instance key column. The elements are not overwritten in the SpatialData object.

The following joins are supported: 'left', 'left_exclusive', 'inner', 'right' and 'right_exclusive'. In case of a 'left' join the SpatialElements are returned in a dictionary as is while the table is filtered to only include matching rows. In case of 'left_exclusive' join None is returned for table while the SpatialElements returned are filtered to only include indices not present in the table. The cases for 'right' joins are symmetric to the 'left' joins. In case of an 'inner' join of SpatialElement(s) and a table, for each an element is returned only containing the rows that are present in both the SpatialElement and table.

For Points and Shapes elements every valid join for argument how is supported. For Labels elements only the 'left' and 'right_exclusive' joins are supported. For Labels, the background label (0) is not included in the output and it will not be returned.

sdata (SpatialData | None (default: None)) – SpatialData object containing all the elements and tables. This parameter can be None; in such case the both the names and values for the elements and the table must be provided.

spatial_element_names (str | list[str] | None (default: None)) – Required. The name(s) of the spatial elements to be joined with the table. If a list of names, and if sdata isNone, the indices must match with the list of SpatialElements passed on by the argument elements.

None, the indices must match with the list of SpatialElements passed on by the argument elements.

spatial_elements (DataArray | DataTree | GeoDataFrame | DataFrame | list[DataArray | DataTree | GeoDataFrame | DataFrame] | None (default: None)) – This parameter should be speficied exactly when sdata is None. The SpatialElement(s) to be joined with the table. In case of a list of SpatialElements the indices must match exactly with the indices in the list of spatial_element_name.

table_name (str | None (default: None)) – The name of the table to join with the spatial elements. Optional, table can be provided instead.

table (AnnData | None (default: None)) – The table to join with the spatial elements. When sdata is not None, table_name can be used instead.

how (Literal['left', 'left_exclusive', 'inner', 'right', 'right_exclusive'] (default: 'left')) – The type of SQL like join to perform, default is 'left'. Options are 'left', 'left_exclusive', 'inner', 'right' and 'right_exclusive'.

match_rows (Literal['no', 'left', 'right'] (default: 'no')) – Whether to match the indices of the element and table and if so how. If 'left', element_indices take priority and if 'right' table instance ids take priority.

tuple[dict[str, Any], AnnData]

: A tuple containing the joined elements as a dictionary and the joined table as an AnnData object.

: A tuple containing the joined elements as a dictionary and the joined table as an AnnData object.

ValueError – If spatial_element_names is not provided.

ValueError – If sdata is None but spatial_elements is not None; if sdata is not None, but spatial_elements is None.

ValueError – If table_name is provided but not present in the SpatialData object, or if table_name is provided but sdata is None.

ValueError – If not exactly one of table_name and table is provided.

ValueError – If no valid elements are provided for the join operation.

ValueError – If the provided join type is not supported.

ValueError – If an incorrect value is given for match_rows.

Function to match elements to a table.

Function to join spatial elements with a table.

Filter the elements and make the indices match those in the table.

sdata (SpatialData) – SpatialData object

element_name (str | list[str]) – The name(s) of the spatial elements to be joined with the table. Not supported for Label elements.

table_name (str) – The name of the table to join with the spatial elements.

tuple[dict[str, Any], AnnData]

: A tuple containing the joined elements as a dictionary and the joined table as an AnnData object.

: A tuple containing the joined elements as a dictionary and the joined table as an AnnData object.

Function to match a table to a spatial element.

General function, to join spatial elements with a table with more control.

Filter the table and reorders the rows to match the instances (rows/labels) of the specified SpatialElement.

sdata (SpatialData) – SpatialData object

element_name (str) – The name of the spatial elements to be joined with the table.

table_name (str (default: 'table')) – The name of the table to match to the element.

: Table with the rows matching the instances of the element

: Table with the rows matching the instances of the element

Function to match a spatial element to a table.

General function, to join spatial elements with a table with more control.

Filter the elements of a SpatialData object to match only the rows present in the table.

sdata (SpatialData) – SpatialData object containing all the elements and tables.

table (AnnData | None (default: None)) – The table to join with the spatial elements. Has precedence over table_name.

table_name (str) – The name of the table to join with the SpatialData object if table is not provided. If table is provided, table_name is used to name the table in the returned SpatialData object.

how (Literal['left', 'left_exclusive', 'inner', 'right', 'right_exclusive'] (default: 'right')) – The type of join to perform. See spatialdata.join_spatialelement_table(). Default is “right”.

Concatenate a list of spatial data objects.

sdatas (Iterable[SpatialData] | dict[str, SpatialData]) – The spatial data objects to concatenate. The names of the elements across the SpatialData objects must be unique. If they are not unique, you can pass a dictionary with the suffixes as keys and the spatial data objects as values. This will rename the names of each SpatialElement to ensure uniqueness of names across SpatialData objects. See more on the notes.

region_key (str | None (default: None)) – The key to use for the region column in the concatenated object. If None and all region_keys are the same, the region_key is used.

instance_key (str | None (default: None)) – The key to use for the instance column in the concatenated object. If None and all instance_keys are the same, the instance_key is used.

concatenate_tables (bool (default: False)) – Whether to merge the tables in case of having the same element name.

obs_names_make_unique (bool (default: True)) – Whether to make the obs_names unique by calling AnnData.obs_names_make_unique() on each table of the concatenated object. If you passed a dictionary with the suffixes as keys and the SpatialData objects as values and if concatenate_tables is True, the obs_names will be made unique by adding the corresponding suffix instead.

modify_tables_inplace (bool (default: False)) – Whether to modify the tables in place. If True, the tables will be modified in place. If False, the tables will be copied before modification. Copying is enabled by default but can be disabled for performance reasons.

attrs_merge (Union[Literal['same', 'unique', 'first', 'only'], Callable[[list[dict[Any, Any]]], dict[Any, Any]], None] (default: None)) – How the elements of .attrs are selected. Uses the same set of strategies as the uns_merge argument of [anndata.concat](https://anndata.readthedocs.io/en/latest/generated/anndata.concat.html)

kwargs (Any) – See anndata.concat() for more details.

: The concatenated spatialdata.SpatialData object.

: The concatenated spatialdata.SpatialData object.

If you pass a dictionary with the suffixes as keys and the SpatialData objects as values, the names of each SpatialElement will be renamed to ensure uniqueness of names across SpatialData objects by adding the corresponding suffix. To ensure the matching between existing table annotations, the region metadata of each table, and the values of the region_key column in each table, will be altered by adding the suffix. In addition, the obs_names of each table will be altered (a suffix will be added). Finally, a suffix will be added to the name of each table iff rename_tables is False.

If you need more control in the renaming, please give us feedback, as we are still trying to find the right balance between ergonomics and control. Also, you are welcome to copy and adjust the code of _fix_ensure_unique_element_names() directly.

Transform a SpatialElement using the transformation to a coordinate system, and returns the transformed element.

data (Any) – SpatialElement to transform.

transformation (BaseTransformation | None (default: None)) – The transformation to apply to the element. This parameter can be used only when maintain_positioning=True, otherwise to_coordinate_system must be used.

maintain_positioning (bool (default: False)) – The default and recommended behavior is to leave this parameter to False. If True, in the transformed element, each transformation that was present in the original element will beprepended with the inverse of the transformation used to transform the data (i.e. the current transformation for which .transform() is called). In this way the data is transformed but the positioning (for each coordinate system) is maintained. A use case is changing the orientation/scale/etc. of the data but keeping the alignment of the data within each coordinate system. If False, the data is transformed and the positioning changes; only the coordinate system in which thedata is transformed to is kept. For raster data, the translation part of the transformation is assigned to the element (see Notes below for more details). Furthermore, for raster data, the returned object will have a translation to take into account for the pixel (0, 0) position. Also, rotated raster data will be padded in the corners with a black color, such padding will be reflected into the rotation. Please see notes for more details of how this parameter interact with xarray.DataArray for raster data.

The default and recommended behavior is to leave this parameter to False.

prepended with the inverse of the transformation used to transform the data (i.e. the current transformation for which .transform() is called). In this way the data is transformed but the positioning (for each coordinate system) is maintained. A use case is changing the orientation/scale/etc. of the data but keeping the alignment of the data within each coordinate system.

data is transformed to is kept. For raster data, the translation part of the transformation is assigned to the element (see Notes below for more details). Furthermore, for raster data, the returned object will have a translation to take into account for the pixel (0, 0) position. Also, rotated raster data will be padded in the corners with a black color, such padding will be reflected into the rotation. Please see notes for more details of how this parameter interact with xarray.DataArray for raster data.

to_coordinate_system (str | None (default: None)) – The coordinate system to which the data should be transformed. The coordinate system must be present in the element.

: SpatialElement: Transformed SpatialElement.

: SpatialElement: Transformed SpatialElement.

An affine transformation contains a linear transformation and a translation. For raster types, only the linear transformation is applied to the data (e.g. the data is rotated or resized), but not the translation part. This means that calling Translation(…).transform(raster_element) will have the same effect as pre-pending the translation to each transformation of the raster element (if maintain_positioning=True), or assigning this translation to the element in the new coordinate system (if maintain_positioning=False). Analougous considerations apply to the black corner padding due to the rotation part of the transformation. We are considering to change this behavior by letting translations modify the coordinates stored with xarray.DataArray; this is tracked here: scverse/spatialdata#308

Rasterize a SpatialData object or a SpatialElement (image, labels, points, shapes).

data (SpatialData | DataArray | DataTree | GeoDataFrame | DataFrame | str) – The SpatialData object or SpatialElement to rasterize. In alternative, the name of the SpatialElement in the SpatialData object, when the SpatialData object is passed to values_sdata.

axes (tuple[str, ...]) – The axes that min_coordinate and max_coordinate refer to.

min_coordinate (list[int | float] | ndarray[tuple[Any, ...], dtype[floating[Any]]]) – The minimum coordinates of the bounding box.

max_coordinate (list[int | float] | ndarray[tuple[Any, ...], dtype[floating[Any]]]) – The maximum coordinates of the bounding box.

target_coordinate_system (str) – The coordinate system in which we define the bounding box. This will also be the coordinate system of the produced rasterized image.

target_unit_to_pixels (float | None (default: None)) – The number of pixels per unit that the target image should have. It is mandatory to specify precisely one of the following options: target_unit_to_pixels, target_width, target_height, target_depth.

target_width (float | None (default: None)) – The width of the target image in units. It is mandatory to specify precisely one of the following options: target_unit_to_pixels, target_width, target_height, target_depth.

target_height (float | None (default: None)) – The height of the target image in units. It is mandatory to specify precisely one of the following options: target_unit_to_pixels, target_width, target_height, target_depth.

target_depth (float | None (default: None)) – The depth of the target image in units. It is mandatory to specify precisely one of the following options: target_unit_to_pixels, target_width, target_height, target_depth.

sdata (SpatialData | None (default: None)) – SpatialData object containing the values to aggregate if value_key refers to values from a table. Must be None when data is a SpatialData object.

value_key (str | None (default: None)) – Name of the column containing the values to aggregate; can refer both to numerical or categorical values. The key can be: the name of a column(s) in the dataframe (Dask DataFrame for points or GeoDataFrame for shapes); the name of obs column(s) in the associated AnnData table (for points, shapes, and labels); the name of a var(s), referring to the column(s) of the X matrix in the table (for points, shapes, and labels). See the notes for more details on the default behavior. Must be None when data is a SpatialData object.

Name of the column containing the values to aggregate; can refer both to numerical or categorical values.

the name of a column(s) in the dataframe (Dask DataFrame for points or GeoDataFrame for shapes);

the name of obs column(s) in the associated AnnData table (for points, shapes, and labels);

the name of a var(s), referring to the column(s) of the X matrix in the table (for points, shapes, and labels).

See the notes for more details on the default behavior. Must be None when data is a SpatialData object.

table_name (str | None (default: None)) – The table optionally containing the value_key and the name of the table in the returned SpatialData object. Must be None when data is a SpatialData object, otherwise it assumes the default value of 'table'.

return_regions_as_labels (bool (default: False)) – By default, single-scale images of shape (c, y, x) are returned. If True, returns labels, shapes and points as labels of shape (y, x) as opposed to an image of shape (c, y, x). Images are always returned as images, and multiscale raster data is always returned as single-scale data.

agg_func (str | Reduction | None (default: None)) – Available only when rasterizing points and shapes. A reduction function from datashader (its name, or a Callable). See the notes for more details on the default behavior. Must be None when data is a SpatialData object.

return_single_channel (bool | None (default: None)) – Only used when rasterizing points and shapes and when value_key refers to a categorical column. If False, each category will be rasterized in a separate channel.

SpatialData | DataArray

: The rasterized SpatialData object or SpatialData supported DataArray. Each SpatialElement will be rasterized into a DataArray (not a DataTree). So if a SpatialData object with elements is passed, a SpatialData object with single-scale images and labels will be returned. When return_regions_as_labels is True, the returned DataArray object will have an attribute called label_index_to_category that maps the label index to the category name. You can access it via returned_data.attrs["label_index_to_category"]. The returned labels will start from 1 (0 is reserved for the background), and will be contiguous.

: The rasterized SpatialData object or SpatialData supported DataArray. Each SpatialElement will be rasterized into a DataArray (not a DataTree). So if a SpatialData object with elements is passed, a SpatialData object with single-scale images and labels will be returned.

When return_regions_as_labels is True, the returned DataArray object will have an attribute called label_index_to_category that maps the label index to the category name. You can access it via returned_data.attrs["label_index_to_category"]. The returned labels will start from 1 (0 is reserved for the background), and will be contiguous.

For images and labels, the parameters value_key, table_name, agg_func, and return_single_channel are not used.

Instead, when rasterizing shapes and points, the following table clarifies the default datashader reduction used for various combinations of parameters.

In particular, the first two rows refer to the default behavior when the parameters (value_key, ‘table_name’, returned_single_channel, agg_func) are kept to their default values.

Explicitly, the default behaviors are as follows.

for points, each pixel counts the number of points belonging to it, (the count function is applied to an artificial column of ones);

for shapes, each pixel gets a single index among the ones of the shapes that intersect it (the index of the shapes is interpreted as a categorical column and then the first function is used).

Rasterizes grid-like binned shapes/points annotated by a table (e.g. Visium HD data).

sdata (SpatialData) – The spatial data object containing the grid-like binned element to be rasterized.

bins (str) – The name SpatialElement which defines the grid-like bins.

table_name (str) – The name of the table annotating the SpatialElement.

col_key (str) – Name of a column in sdata[table_name].obs containing the column indices (integer) for the bins.

row_key (str) – Name of a column in sdata[table_name].obs containing the row indices (integer) for the bins.

value_key (str | list[str] | None (default: None)) – The key(s) (obs columns/var names) in the table that will be used to rasterize the bins. If None, all the var names will be used, and the returned object will be lazily constructed. Ignored if return_region_as_labels is True.

return_regions_as_labels – If False this function returns a xarray.DataArray of shape (c, y, x) with dimension of c equal to the number of key(s) specified in value_key, or the number of var names in table_name if value_key is None. If True, will return labels of shape (y, x), where each bin of the bins element will be represented as a pixel. The table by default will not be set to annotate the new rasterized labels; this can be achieved using the helper function spatialdata.rasterize_bins_link_table_to_labels().

: A spatial image object created by rasterizing the specified bins from the spatial data.

: A spatial image object created by rasterizing the specified bins from the spatial data.

Before calling this function you should ensure that the data geometries are organized in grid-like bins (e.g. Visium HD data, but not Visium data). Also you should ensure that bin indices (integer) are defined in the .obs dataframe of the table associated with the spatial geometries. If variables from table.X are being rasterized (typically, gene counts), then the table should be a csc_matrix matrix (this can be done by calling sdata[table_name].X = sdata[table_name].X.tocsc()).

The returned image will have one pixel for each bin, and a coordinate transformation to map the image to the original data orientation. In particular, the bins of Visium HD data are in a grid that is slightly rotated; the coordinate transformation will adjust for this, so that the returned data is aligned to the original geometries.

If spatialdata-plot is used to visualized the returned image, the parameter scale='full' needs to be passed to .render_shapes(), to disable an automatic rasterization that would confict with the rasterization performed here.

Change the annotation target of the table to the rasterized labels.

This function should be called after having rasterized the bins (calling rasterize_bins() with return_regions_as_labels=True) and after having added the rasterized labels to the spatial data object.

sdata (SpatialData) – The spatial data object containing the rasterized labels.

table_name (str) – The name of the table to be annotated.

rasterized_labels_name (str) – The name of the rasterized labels in the spatial data object.

Convert a set of geometries (2D/3D labels, 2D shapes) to approximated circles/spheres.

data (DataArray | DataTree | GeoDataFrame | DataFrame) – The SpatialElement representing the geometries to approximate as circles/spheres.

radius (float | ndarray[tuple[Any, ...], dtype[floating[Any]]] | None (default: None)) – Radius/radii for the circles. For points elements, radius can either be specified as an argument, or be a columnof the dataframe. For non-points elements, radius must be None.

of the dataframe. For non-points elements, radius must be None.

: The approximated circles/spheres.

: The approximated circles/spheres.

The approximation is done by computing the centroids and the area/volume of the geometries. The geometries are then replaced by circles/spheres with the same centroids and area/volume.

Convert a set of geometries (2D labels, 2D shapes) to approximated 2D polygons/multypolygons.

For optimal performance when converting rasters (xarray.DataArray or datatree.DataTree) to polygons, it is recommended to configure Dask to use ‘processes’ rather than ‘threads’. For example, you can set this configuration with:

data (DataArray | DataTree | GeoDataFrame | DataFrame) – The SpatialElement representing the geometries to approximate as 2D polygons/multipolygons.

buffer_resolution (int | None (default: None)) – Used only when constructing polygons from circles. Value of the resolution parement for the buffer() internal call.

: The approximated 2D polygons/multipolygons in the specified coordinate system.

: The approximated 2D polygons/multipolygons in the specified coordinate system.

Aggregate values by given region.

values_sdata (SpatialData | None (default: None)) – SpatialData object containing the values to aggregate: if None, values must be a SpatialElement; if not None, values must be a string.

values (DataFrame | GeoDataFrame | DataArray | DataTree | str) – The values to aggregate: if values_sdata is None, must be a SpatialElement, otherwise must be a string specifying the name of the SpatialElement in values_sdata

by_sdata (SpatialData | None (default: None)) – Regions to aggregate by: if None, by must be a SpatialElement; if not None, by must be a string.

by (GeoDataFrame | DataArray | DataTree | str) – The regions to aggregate by: if by_sdata is None, must be a SpatialElement, otherwise must be a string specifying the name of the SpatialElement in by_sdata

value_key (list[str] | str | None (default: None)) – Name (or list of names) of the columns containing the values to aggregate; can refer both to numerical or categorical values. If the values are categorical, value_key can’t be a list. The key can be: the name of a column(s) in the dataframe (Dask DataFrame for points or GeoDataFrame for shapes); the name of obs column(s) in the associated AnnData table (for points, shapes and labels); the name of a var(s), referring to the column(s) of the X matrix in the table (for points, shapes and labels). If nothing is passed here, it defaults to the equivalent of a column of ones. Defaults to FEATURE_KEY for points (if present).

Name (or list of names) of the columns containing the values to aggregate; can refer both to numerical or categorical values. If the values are categorical, value_key can’t be a list.

the name of a column(s) in the dataframe (Dask DataFrame for points or GeoDataFrame for shapes);

the name of obs column(s) in the associated AnnData table (for points, shapes and labels);

the name of a var(s), referring to the column(s) of the X matrix in the table (for points, shapes and labels).

If nothing is passed here, it defaults to the equivalent of a column of ones. Defaults to FEATURE_KEY for points (if present).

agg_func (str | list[str] (default: 'sum')) – Aggregation function to apply over point values, e.g. "mean", "sum", "count". Passed to pandas.DataFrame.groupby.agg() or to xrspatial.zonal_stats() according to the type of values.

target_coordinate_system (str (default: 'global')) – Coordinate system to transform to before aggregating.

fractions (bool (default: False)) – Adjusts for partial areas overlap between regions in values and by. More precisely: in the case in which a region in by partially overlaps with a region in values, this setting specifies whether the value to aggregate should be considered as it is (fractions = False) or it is to be multiplied by the following ratio: “area of the intersection between the two regions” / “area of the region in values”. Additional details: default is fractions = False. when aggregating points this parameter must be left to False, as the points don’t have area (otherwisea table of zeros would be obtained); for categorical values "count" and "sum" are equivalent when fractions = False, but whenfractions = True, "count" and "sum" are different: count would give not meaningful results and so it’s not allowed, while "sum" actually sums the values of the intersecting regions, and should therefore be used. aggregating categorical values with agg_func = "mean" is not allowed as it give not meaningful results.

Adjusts for partial areas overlap between regions in values and by. More precisely: in the case in which a region in by partially overlaps with a region in values, this setting specifies whether the value to aggregate should be considered as it is (fractions = False) or it is to be multiplied by the following ratio: “area of the intersection between the two regions” / “area of the region in values”.

default is fractions = False.

a table of zeros would be obtained);

fractions = True, "count" and "sum" are different: count would give not meaningful results and so it’s not allowed, while "sum" actually sums the values of the intersecting regions, and should therefore be used.

aggregating categorical values with agg_func = "mean" is not allowed as it give not meaningful results.

region_key (str (default: 'region')) – Name that will be given to the new region column in the returned aggregated table.

instance_key (str (default: 'instance_id')) – Name that will be given to the new instance id column in the returned aggregated table.

deepcopy (bool (default: True)) – Whether to deepcopy the shapes in the returned SpatialData object. If the shapes are large (e.g. large multiscale labels), you may consider disabling the deepcopy to use a lazy Dask representation.

table_name (str | None (default: None)) – The table optionally containing the value_key and the name of the table in the returned SpatialData object.

buffer_resolution (int (default: 16)) – Resolution parameter to pass to the of the .buffer() method to convert circles to polygons. A higher value results in a more accurate representation of the circle, but also in a more complex polygon and computation.

kwargs (Any) – Additional keyword arguments to pass to xrspatial.zonal_stats().

: Returns a SpatialData object with the by shapes as SpatialElement and a table with the aggregated values annotating the shapes. If value_key refers to a categorical variable, the table in the SpaitalData object has shape (by.shape[0], <n categories>).

: Returns a SpatialData object with the by shapes as SpatialElement and a table with the aggregated values annotating the shapes.

If value_key refers to a categorical variable, the table in the SpaitalData object has shape (by.shape[0], <n categories>).

This function returns a SpatialData object, so to access the aggregated table you can use the table attribute`.

The shapes in the returned SpatialData objects are a reference to the original one. If you want them to be a different object you can do a deepcopy manually (this loads the data into memory), or you can save the SpatialData object to disk and reload it (this keeps the data lazily represented).

When aggregation points by shapes, the current implementation loads all the points into memory and thus could lead to a large memory usage. This Github issue scverse/spatialdata#210 keeps track of the changes required to address this behavior.

Apply a callable to raster data.

Applies a func callable to raster data. If blockwise is set to True, distributed processing will be achieved with:

dask.array.map_overlap() if depth is not None

dask.array.map_blocks(), if depth is None

otherwise func is applied to the full data.

data (DataArray | DataTree) – The data to process. It can be a xarray.DataArray or datatree.DataTree. If it’s a DataTree, the callable is applied to the first scale (scale0, the full-resolution data).

func (Callable[[Array], Array]) – The callable that is applied to the data.

func_kwargs (Mapping[str, Any] (default: mappingproxy({}))) – Additional keyword arguments to pass to the callable func.

blockwise (bool (default: True)) – If True, func will be distributed with dask.array.map_overlap() or dask.array.map_blocks(), otherwise func is applied to the full data. If False, depth, chunks and kwargs are ignored.

depth (int | tuple[int, ...] | dict[int, int] | None (default: None)) – Specifies the overlap between chunks, i.e. the number of elements that each chunk should share with its neighboring chunks. If not None, distributed processing will be achieved with dask.array.map_overlap(), otherwise with dask.array.map_blocks().

chunks (tuple[tuple[int, ...], ...] | None (default: None)) – Chunk shape of resulting blocks if the callable does not preserve the data shape. For example, if the input block has shape: (3,100,100) and the resulting block after the map_raster call has shape: (1, 100,100), the argument chunks should be passed accordingly. Passed to dask.array.map_overlap() or dask.array.map_blocks(). Ignored if blockwise is False.

c_coords (Iterable[int] | Iterable[str] | None (default: None)) – The channel coordinates for the output data. If not provided, the channel coordinates of the input data are used. If the callable func is expected to change the number of channel coordinates, this argument should be provided, otherwise will default to range(len(output_coords)).

dims (tuple[str, ...] | None (default: None)) – The dimensions of the output data. If not provided, the dimensions of the input data are used. It must be specified if the callable changes the data dimensions, e.g. ('c', 'y', 'x') -> ('y', 'x').

transformations (dict[str, Any] | None (default: None)) – The transformations of the output data. If not provided, the transformations of the input data are copied to the output data. It should be specified if the callable changes the data transformations.

relabel (bool (default: True)) – Whether to relabel the blocks of the output data. This option is ignored when the output data is not a labels layer (i.e., when dims does not contain c). It is recommended to enable relabeling if func returns labels that are not unique across chunks. Relabeling will be done by performing a bit shift. When a cell or entity to be labeled is split between two adjacent chunks, the current implementation does not assign the same label across blocks. See scverse/spatialdata#664 for discussion.

kwargs (Any) – Additional keyword arguments to pass to dask.array.map_overlap() or dask.array.map_blocks(). Ignored if blockwise is set to False.

: The processed data as a xarray.DataArray.

: The processed data as a xarray.DataArray.

Remove padding from a raster type that was eventually added by the rotation component of a transformation.

raster (DataArray | DataTree) – The raster to unpad. Contiguous zero values are considered padding.

: The unpadded raster.

: The unpadded raster.

Relabels integers in a Dask array sequentially.

This function assigns sequential labels to the integers in a Dask array starting from 1. For example, if the unique values in the input array are [0, 9, 5], they will be relabeled to [0, 1, 2] respectively. Note that currently if a cell or entity to be labeled is split across adjacent chunks the same label is not assigned to the cell across blocks. See discussion scverse/spatialdata#664.

arr (Array) – input array.

: The relabeled array.

: The relabeled array.

Check if two data extents, as returned by get_extent() are equal up to approximation errors.

extent0 (dict[str, tuple[float, float]]) – The first data extent.

extent1 (dict[str, tuple[float, float]]) – The second data extent.

atol (float (default: 0.1)) – The absolute tolerance to use when comparing the extents.

: Whether the extents are equal or not.

: Whether the extents are equal or not.

The default value of atol is currently high because of a bug of rasterize() that makes the extent of the rasterized data slightly different from the extent of the original data. This bug is tracked in scverse/spatialdata#165

Deepcopy a SpatialData or SpatialElement object.

Deepcopy will load the data in memory. Using this function for large Dask-backed objects is discouraged. In that case, please save the SpatialData object to a different disk location and read it back again.

element (SpatialData | DataArray | DataTree | GeoDataFrame | DataFrame | AnnData) – The SpatialData or SpatialElement object to deepcopy

SpatialData | DataArray | DataTree | GeoDataFrame | DataFrame | AnnData

: A deepcopy of the SpatialData or SpatialElement object

: A deepcopy of the SpatialData or SpatialElement object

The order of the columns for a deepcopied points element may be differ from the original one, please see more here: scverse/spatialdata#486

Access the data/attribute of the pyramid levels of a multiscale spatial image.

image (DataTree) – The multiscale spatial image.

attr (str | None (default: None)) – If None, return the data of the pyramid level as a DataArray, if not None, return the specified attribute within the DataArray data.

n (int | None (default: None)) – If not None, return only the n pyramid level.

: The pyramid levels data (or an attribute of it) as a list or a generator.

: The pyramid levels data (or an attribute of it) as a list or a generator.

Sanitize a name to comply with SpatialData naming rules.

This function converts invalid names into valid ones by: 1. Converting to string if not already 2. Removing invalid characters 3. Handling special cases like “__” prefix 4. Ensuring the name is not empty 5. Handling special cases for dataframe columns

See a discussion on the naming rules, and how to avoid naming collisions, here: scverse/spatialdata#707

name (str) – The name to sanitize

is_dataframe_column (bool (default: False)) – Whether this name is for a dataframe column (additional restrictions apply)

: A sanitized version of the name that complies with SpatialData naming rules. If a santized name cannoted be generated, it returns “unnamed”.

: A sanitized version of the name that complies with SpatialData naming rules. If a santized name cannoted be generated, it returns “unnamed”.

Sanitize all keys in an AnnData table to comply with SpatialData naming rules.

This function sanitizes all keys in obs, var, obsm, obsp, varm, varp, uns, and layers while maintaining case-insensitive uniqueness. It can either modify the table in-place or return a new sanitized copy.

See a discussion on the naming rules here: scverse/spatialdata#707

data (AnnData) – The AnnData table to sanitize

inplace (bool (default: True)) – Whether to modify the table in-place or return a new copy

: If inplace is False, returns a new AnnData object with sanitized keys. If inplace is True, returns None as the original object is modified.

: If inplace is False, returns a new AnnData object with sanitized keys. If inplace is True, returns None as the original object is modified.

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
SpatialData
```

Example 2 (unknown):
```unknown
bounding_box_query()
```

Example 3 (unknown):
```unknown
polygon_query()
```

Example 4 (unknown):
```unknown
get_values()
```

Example 5 (unknown):
```unknown
get_element_instances()
```

Example 6 (unknown):
```unknown
get_extent()
```

Example 7 (unknown):
```unknown
get_centroids()
```

Example 8 (unknown):
```unknown
join_spatialelement_table()
```

Example 9 (unknown):
```unknown
match_element_to_table()
```

Example 10 (unknown):
```unknown
match_table_to_element()
```

Example 11 (unknown):
```unknown
match_sdata_to_table()
```

Example 12 (unknown):
```unknown
concatenate()
```

Example 13 (unknown):
```unknown
transform()
```

Example 14 (unknown):
```unknown
rasterize()
```

Example 15 (unknown):
```unknown
rasterize_bins()
```

Example 16 (unknown):
```unknown
rasterize_bins_link_table_to_labels()
```

Example 17 (unknown):
```unknown
to_circles()
```

Example 18 (unknown):
```unknown
to_polygons()
```

Example 19 (unknown):
```unknown
aggregate()
```

Example 20 (unknown):
```unknown
map_raster()
```

Example 21 (unknown):
```unknown
unpad_raster()
```

Example 22 (unknown):
```unknown
relabel_sequential()
```

Example 23 (unknown):
```unknown
are_extents_equal()
```

Example 24 (unknown):
```unknown
get_pyramid_levels()
```

Example 25 (unknown):
```unknown
sanitize_name()
```

Example 26 (unknown):
```unknown
sanitize_table()
```

Example 27 (unknown):
```unknown
SpatialData
```

Example 28 (unknown):
```unknown
SpatialData
```

Example 29 (unknown):
```unknown
sdata.query.bounding_box(...)
```

Example 30 (unknown):
```unknown
GeoDataFrame
```

Example 31 (unknown):
```unknown
SpatialData
```

Example 32 (unknown):
```unknown
min_coordinate
```

Example 33 (unknown):
```unknown
max_coordinate
```

Example 34 (unknown):
```unknown
GeoDataFrame
```

Example 35 (unknown):
```unknown
SpatialData
```

Example 36 (unknown):
```unknown
SpatialData
```

Example 37 (unknown):
```unknown
SpatialData
```

Example 38 (unknown):
```unknown
sdata.query.polygon(...)
```

Example 39 (unknown):
```unknown
GeoDataFrame
```

Example 40 (unknown):
```unknown
SpatialData
```

Example 41 (unknown):
```unknown
MultiPolygon
```

Example 42 (unknown):
```unknown
SpatialData
```

Example 43 (unknown):
```unknown
GeoDataFrame
```

Example 44 (unknown):
```unknown
SpatialData
```

Example 45 (unknown):
```unknown
GeoDataFrame
```

Example 46 (unknown):
```unknown
SpatialData
```

Example 47 (unknown):
```unknown
GeoDataFrame
```

Example 48 (unknown):
```unknown
SpatialData
```

Example 49 (unknown):
```unknown
GeoDataFrame
```

Example 50 (unknown):
```unknown
SpatialData
```

Example 51 (unknown):
```unknown
SpatialElement
```

Example 52 (unknown):
```unknown
coordinate_system
```

Example 53 (unknown):
```unknown
SpatialElement
```

Example 54 (unknown):
```unknown
[minx, miny, maxx, maxy] = [0, 0, 0, 1.414]
```

Example 55 (unknown):
```unknown
[minx, miny, maxx, maxy] = [-0.707, 0, 0.707, 1.414]
```

Example 56 (unknown):
```unknown
GeoDataFrame
```

Example 57 (unknown):
```unknown
Multipolygon
```

Example 58 (unknown):
```unknown
SpatialData
```

Example 59 (unknown):
```unknown
'left_exclusive'
```

Example 60 (unknown):
```unknown
'right_exclusive'
```

Example 61 (unknown):
```unknown
'left_exclusive'
```

Example 62 (unknown):
```unknown
'right_exclusive'
```

Example 63 (unknown):
```unknown
SpatialData
```

Example 64 (unknown):
```unknown
GeoDataFrame
```

Example 65 (unknown):
```unknown
GeoDataFrame
```

Example 66 (unknown):
```unknown
spatial_element_name
```

Example 67 (unknown):
```unknown
'left_exclusive'
```

Example 68 (unknown):
```unknown
'right_exclusive'
```

Example 69 (unknown):
```unknown
'left_exclusive'
```

Example 70 (unknown):
```unknown
'right_exclusive'
```

Example 71 (unknown):
```unknown
spatial_element_names
```

Example 72 (unknown):
```unknown
spatial_elements
```

Example 73 (unknown):
```unknown
spatial_elements
```

Example 74 (unknown):
```unknown
SpatialData
```

Example 75 (unknown):
```unknown
match_element_to_table
```

Example 76 (unknown):
```unknown
join_spatialelement_table
```

Example 77 (unknown):
```unknown
SpatialData
```

Example 78 (unknown):
```unknown
match_table_to_element
```

Example 79 (unknown):
```unknown
join_spatialelement_table
```

Example 80 (unknown):
```unknown
SpatialData
```

Example 81 (unknown):
```unknown
match_element_to_table
```

Example 82 (unknown):
```unknown
join_spatialelement_table
```

Example 83 (unknown):
```unknown
SpatialData
```

Example 84 (unknown):
```unknown
SpatialData
```

Example 85 (unknown):
```unknown
'left_exclusive'
```

Example 86 (unknown):
```unknown
'right_exclusive'
```

Example 87 (unknown):
```unknown
spatialdata.join_spatialelement_table()
```

Example 88 (unknown):
```unknown
SpatialData
```

Example 89 (unknown):
```unknown
SpatialData
```

Example 90 (unknown):
```unknown
SpatialData
```

Example 91 (unknown):
```unknown
SpatialData
```

Example 92 (unknown):
```unknown
SpatialElement
```

Example 93 (unknown):
```unknown
SpatialData
```

Example 94 (unknown):
```unknown
instance_key
```

Example 95 (unknown):
```unknown
AnnData.obs_names_make_unique()
```

Example 96 (unknown):
```unknown
SpatialData
```

Example 97 (unknown):
```unknown
concatenate_tables
```

Example 98 (unknown):
```unknown
anndata.concat()
```

Example 99 (unknown):
```unknown
SpatialData
```

Example 100 (unknown):
```unknown
spatialdata.SpatialData
```

Example 101 (unknown):
```unknown
SpatialData
```

Example 102 (unknown):
```unknown
SpatialElement
```

Example 103 (unknown):
```unknown
SpatialData
```

Example 104 (unknown):
```unknown
rename_tables
```

Example 105 (unknown):
```unknown
_fix_ensure_unique_element_names()
```

Example 106 (unknown):
```unknown
BaseTransformation
```

Example 107 (unknown):
```unknown
maintain_positioning=True
```

Example 108 (unknown):
```unknown
to_coordinate_system
```

Example 109 (unknown):
```unknown
SpatialData
```

Example 110 (unknown):
```unknown
SpatialElement
```

Example 111 (unknown):
```unknown
SpatialData
```

Example 112 (unknown):
```unknown
GeoDataFrame
```

Example 113 (unknown):
```unknown
SpatialData
```

Example 114 (unknown):
```unknown
SpatialElement
```

Example 115 (unknown):
```unknown
SpatialElement
```

Example 116 (unknown):
```unknown
SpatialData
```

Example 117 (unknown):
```unknown
SpatialData
```

Example 118 (unknown):
```unknown
values_sdata
```

Example 119 (unknown):
```unknown
min_coordinate
```

Example 120 (unknown):
```unknown
max_coordinate
```

Example 121 (unknown):
```unknown
target_unit_to_pixels
```

Example 122 (unknown):
```unknown
target_width
```

Example 123 (unknown):
```unknown
target_height
```

Example 124 (unknown):
```unknown
target_depth
```

Example 125 (unknown):
```unknown
target_unit_to_pixels
```

Example 126 (unknown):
```unknown
target_width
```

Example 127 (unknown):
```unknown
target_height
```

Example 128 (unknown):
```unknown
target_depth
```

Example 129 (unknown):
```unknown
target_unit_to_pixels
```

Example 130 (unknown):
```unknown
target_width
```

Example 131 (unknown):
```unknown
target_height
```

Example 132 (unknown):
```unknown
target_depth
```

Example 133 (unknown):
```unknown
target_unit_to_pixels
```

Example 134 (unknown):
```unknown
target_width
```

Example 135 (unknown):
```unknown
target_height
```

Example 136 (unknown):
```unknown
target_depth
```

Example 137 (unknown):
```unknown
SpatialData
```

Example 138 (unknown):
```unknown
SpatialData
```

Example 139 (unknown):
```unknown
SpatialData
```

Example 140 (unknown):
```unknown
GeoDataFrame
```

Example 141 (unknown):
```unknown
SpatialData
```

Example 142 (unknown):
```unknown
SpatialData
```

Example 143 (unknown):
```unknown
SpatialData
```

Example 144 (unknown):
```unknown
SpatialData
```

Example 145 (unknown):
```unknown
SpatialData
```

Example 146 (unknown):
```unknown
SpatialData
```

Example 147 (unknown):
```unknown
SpatialElement
```

Example 148 (unknown):
```unknown
SpatialData
```

Example 149 (unknown):
```unknown
SpatialData
```

Example 150 (unknown):
```unknown
return_regions_as_labels
```

Example 151 (unknown):
```unknown
label_index_to_category
```

Example 152 (unknown):
```unknown
returned_data.attrs["label_index_to_category"]
```

Example 153 (unknown):
```unknown
return_single_channel
```

Example 154 (unknown):
```unknown
returned_single_channel
```

Example 155 (unknown):
```unknown
SpatialData
```

Example 156 (unknown):
```unknown
sdata[table_name].obs
```

Example 157 (unknown):
```unknown
sdata[table_name].obs
```

Example 158 (unknown):
```unknown
return_region_as_labels
```

Example 159 (unknown):
```unknown
xarray.DataArray
```

Example 160 (unknown):
```unknown
spatialdata.rasterize_bins_link_table_to_labels()
```

Example 161 (unknown):
```unknown
sdata[table_name].X = sdata[table_name].X.tocsc()
```

Example 162 (unknown):
```unknown
spatialdata-plot
```

Example 163 (unknown):
```unknown
scale='full'
```

Example 164 (unknown):
```unknown
.render_shapes()
```

Example 165 (unknown):
```unknown
rasterize_bins()
```

Example 166 (unknown):
```unknown
return_regions_as_labels=True
```

Example 167 (unknown):
```unknown
SpatialData
```

Example 168 (unknown):
```unknown
GeoDataFrame
```

Example 169 (unknown):
```unknown
GeoDataFrame
```

Example 170 (unknown):
```unknown
xarray.DataArray
```

Example 171 (unknown):
```unknown
datatree.DataTree
```

Example 172 (python):
```python
>>> import dask
>>> dask.config.set(scheduler='processes')
```

Example 173 (unknown):
```unknown
GeoDataFrame
```

Example 174 (unknown):
```unknown
GeoDataFrame
```

Example 175 (unknown):
```unknown
SpatialData
```

Example 176 (unknown):
```unknown
GeoDataFrame
```

Example 177 (unknown):
```unknown
values_sdata
```

Example 178 (unknown):
```unknown
values_sdata
```

Example 179 (unknown):
```unknown
SpatialData
```

Example 180 (unknown):
```unknown
GeoDataFrame
```

Example 181 (unknown):
```unknown
GeoDataFrame
```

Example 182 (unknown):
```unknown
FEATURE_KEY
```

Example 183 (unknown):
```unknown
pandas.DataFrame.groupby.agg()
```

Example 184 (unknown):
```unknown
xrspatial.zonal_stats()
```

Example 185 (unknown):
```unknown
fractions = False
```

Example 186 (unknown):
```unknown
fractions = False
```

Example 187 (unknown):
```unknown
fractions = False
```

Example 188 (unknown):
```unknown
fractions = True
```

Example 189 (unknown):
```unknown
agg_func = "mean"
```

Example 190 (unknown):
```unknown
'instance_id'
```

Example 191 (unknown):
```unknown
SpatialData
```

Example 192 (unknown):
```unknown
SpatialData
```

Example 193 (unknown):
```unknown
xrspatial.zonal_stats()
```

Example 194 (unknown):
```unknown
SpatialData
```

Example 195 (unknown):
```unknown
SpatialData
```

Example 196 (unknown):
```unknown
SpaitalData
```

Example 197 (python):
```python
by.shape[0]
```

Example 198 (unknown):
```unknown
SpatialData
```

Example 199 (unknown):
```unknown
SpatialData
```

Example 200 (unknown):
```unknown
SpatialData
```

Example 201 (unknown):
```unknown
dask.array.map_overlap()
```

Example 202 (unknown):
```unknown
dask.array.map_blocks()
```

Example 203 (unknown):
```unknown
xarray.DataArray
```

Example 204 (unknown):
```unknown
datatree.DataTree
```

Example 205 (unknown):
```unknown
mappingproxy({})
```

Example 206 (unknown):
```unknown
dask.array.map_overlap()
```

Example 207 (unknown):
```unknown
dask.array.map_blocks()
```

Example 208 (unknown):
```unknown
dask.array.map_overlap()
```

Example 209 (unknown):
```unknown
dask.array.map_blocks()
```

Example 210 (unknown):
```unknown
shape: (3,100,100)
```

Example 211 (unknown):
```unknown
shape: (1, 100,100)
```

Example 212 (unknown):
```unknown
dask.array.map_overlap()
```

Example 213 (unknown):
```unknown
dask.array.map_blocks()
```

Example 214 (unknown):
```unknown
range(len(output_coords))
```

Example 215 (unknown):
```unknown
('c', 'y', 'x') -> ('y', 'x')
```

Example 216 (unknown):
```unknown
dask.array.map_overlap()
```

Example 217 (unknown):
```unknown
dask.array.map_blocks()
```

Example 218 (unknown):
```unknown
xarray.DataArray
```

Example 219 (unknown):
```unknown
get_extent()
```

Example 220 (unknown):
```unknown
rasterize()
```

Example 221 (unknown):
```unknown
SpatialData
```

Example 222 (unknown):
```unknown
GeoDataFrame
```

Example 223 (unknown):
```unknown
SpatialData
```

Example 224 (unknown):
```unknown
GeoDataFrame
```

Example 225 (unknown):
```unknown
>>> sanitize_name("my@invalid#name")
'my_invalid_name'
>>> sanitize_name("__private")
'private'
>>> sanitize_name("_index", is_dataframe_column=True)
'index'
```

Example 226 (python):
```python
>>> import anndata as ad
>>> adata = ad.AnnData(obs=pd.DataFrame({"@invalid#": [1, 2]}))
>>> # Create a new sanitized copy
>>> sanitized = sanitize_table(adata)
>>> print(sanitized.obs.columns)
Index(['invalid_'], dtype='object')
>>> # Or modify in-place
>>> sanitize_table(adata, inplace=True)
>>> print(adata.obs.columns)
Index(['invalid_'], dtype='object')
```

Example 227 (unknown):
```unknown
bounding_box_query()
```

Example 228 (unknown):
```unknown
polygon_query()
```

Example 229 (unknown):
```unknown
get_values()
```

Example 230 (unknown):
```unknown
get_element_instances()
```

Example 231 (unknown):
```unknown
get_extent()
```

Example 232 (unknown):
```unknown
get_centroids()
```

Example 233 (unknown):
```unknown
join_spatialelement_table()
```

Example 234 (unknown):
```unknown
match_element_to_table()
```

Example 235 (unknown):
```unknown
match_table_to_element()
```

Example 236 (unknown):
```unknown
match_sdata_to_table()
```

Example 237 (unknown):
```unknown
concatenate()
```

Example 238 (unknown):
```unknown
transform()
```

Example 239 (unknown):
```unknown
rasterize()
```

Example 240 (unknown):
```unknown
rasterize_bins()
```

Example 241 (unknown):
```unknown
rasterize_bins_link_table_to_labels()
```

Example 242 (unknown):
```unknown
to_circles()
```

Example 243 (unknown):
```unknown
to_polygons()
```

Example 244 (unknown):
```unknown
aggregate()
```

Example 245 (unknown):
```unknown
map_raster()
```

Example 246 (unknown):
```unknown
unpad_raster()
```

Example 247 (unknown):
```unknown
relabel_sequential()
```

Example 248 (unknown):
```unknown
are_extents_equal()
```

Example 249 (unknown):
```unknown
get_pyramid_levels()
```

Example 250 (unknown):
```unknown
sanitize_name()
```

Example 251 (unknown):
```unknown
sanitize_table()
```

---

## Data Loaders — spatialdata

**URL:** http://127.0.0.1:9179/en_latest_api_dataloader.html

**Contents:**
- Data Loaders
- Contents
- Data Loaders#

torch.utils.data.Dataset for loading tiles from a spatialdata.SpatialData object.

By default, the dataset returns a spatialdata.SpatialData object, but when return_annotations is not None, the dataset returns a tuple containing:

the tile image, centered in the target coordinate system of the region.

a vector or scalar value from the table.

sdata (SpatialData) – The spatialdata.SpatialData object.

regions_to_images (dict[str, str]) – A mapping between regions (labels, shapes) and images. The regions’ centroids will be the tile centers, while the images will be used to get the pixel values.

regions_to_coordinate_systems (dict[str, str]) – A mapping between regions and coordinate systems. The coordinate systems are used to transform both the centroid coordinates of the regions and the images.

tile_scale (float (default: 1.0)) – This parameter is used to determine the size (width and height) of the tiles. Each tile will have size in units equal to tile_scale times the diameter of the circle that approximates (=same area) the region that defines the tile. For example, suppose the regions to be multiscale labels; this is how the tiles are created: for each tile, each label region is approximated with a circle with the same area of the label region. The tile is then created as having the width/height equal to the diameter of the circle, multiplied by tile_scale. If tile_dim_in_units is passed, tile_scale is ignored.

This parameter is used to determine the size (width and height) of the tiles. Each tile will have size in units equal to tile_scale times the diameter of the circle that approximates (=same area) the region that defines the tile.

For example, suppose the regions to be multiscale labels; this is how the tiles are created:

for each tile, each label region is approximated with a circle with the same area of the label region.

The tile is then created as having the width/height equal to the diameter of the circle, multiplied by tile_scale.

If tile_dim_in_units is passed, tile_scale is ignored.

tile_dim_in_units (float | None (default: None)) – The dimension of the requested tile in the units of the target coordinate system. This specifies the extent of the tile; this parameter is not related to the size in pixel of each returned tile. If tile_dim_in_units is passed, tile_scale is ignored.

rasterize (bool (default: False)) – If True, the images are rasterized using spatialdata.rasterize() into the target coordinate system; this applies the coordinate transformations to the data. If False, the images are queried using spatialdata.bounding_box_query() from the pixel coordinate system; this back-transforms the target tile into the pixel coordinates. If the back-transformed tile is not aligned with the pixel grid, the returned tile will correspond to the bounding box of the back-transformed tile (so that the returned tile is axis-aligned to the pixel grid).

return_annotations (str | list[str] | None (default: None)) – If not None, one or more values from the table are returned together with the image tile in a tuple. Only columns in anndata.AnnData.obs and anndata.AnnData.X can be returned. If None, it will return a SpatialData object with the table consisting of the row that annotates the region from which the tile was extracted.

table_name (str | None (default: None)) – The name of the table in the SpatialData object to be used for the annotations. Currently only a single table is supported. If you have multiple tables, you can concatenate them into a single table that annotates multiple regions.

transform (Callable[[Any], Any] | None (default: None)) – A data transformations (for instance, a normalization operation; not to be confused with a coordinate transformation) to be applied to the image and the table value. It is a Callable, with Any as return type, that takes as input the (image, table_value) tuple (when return_annotations is not None) or a Callable that takes as input the SpatialData object (when return_annotations is None).

rasterize_kwargs (Mapping[str, Any] (default: mappingproxy({}))) – Keyword arguments passed to spatialdata.rasterize() if rasterize is True. This argument can be used in particular to choose the pixel dimension of the produced image tiles; please refer to the spatialdata.rasterize() documentation for this use case.

torch.utils.data.Dataset for loading tiles from a spatialdata.SpatialData.

List of coordinate systems in the dataset.

DataFrame with the metadata of the tiles.

It contains the following columns:

instance: the name of the instance in the region.

cs: the coordinate system of the region-image pair.

region: the name of the region.

image: the name of the image.

AnnData table filtered by the region and cs present in the dataset.

Dimensions of the dataset.

List of regions in the dataset.

The original SpatialData object.

DataFrame with the index of tiles.

It contains axis coordinates of the centroids, and extent of the tiles. For example, for a 2D image, it contains the following columns:

x: the x coordinate of the centroid.

y: the y coordinate of the centroid.

extent: the extent of the tile.

minx: the minimum x coordinate of the tile.

miny: the minimum y coordinate of the tile.

maxx: the maximum x coordinate of the tile.

maxy: the maximum y coordinate of the tile.

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
SpatialData
```

Example 2 (unknown):
```unknown
ImageTilesDataset
```

Example 3 (unknown):
```unknown
ImageTilesDataset.coordinate_systems
```

Example 4 (unknown):
```unknown
ImageTilesDataset.dataset_index
```

Example 5 (unknown):
```unknown
ImageTilesDataset.dataset_table
```

Example 6 (unknown):
```unknown
ImageTilesDataset.dims
```

Example 7 (unknown):
```unknown
ImageTilesDataset.regions
```

Example 8 (unknown):
```unknown
ImageTilesDataset.sdata
```

Example 9 (unknown):
```unknown
ImageTilesDataset.tiles_coords
```

Example 10 (unknown):
```unknown
torch.utils.data.Dataset
```

Example 11 (unknown):
```unknown
spatialdata.SpatialData
```

Example 12 (unknown):
```unknown
spatialdata.SpatialData
```

Example 13 (unknown):
```unknown
return_annotations
```

Example 14 (unknown):
```unknown
SpatialData
```

Example 15 (unknown):
```unknown
spatialdata.SpatialData
```

Example 16 (unknown):
```unknown
tile_dim_in_units
```

Example 17 (unknown):
```unknown
tile_dim_in_units
```

Example 18 (unknown):
```unknown
spatialdata.rasterize()
```

Example 19 (unknown):
```unknown
spatialdata.bounding_box_query()
```

Example 20 (unknown):
```unknown
anndata.AnnData.obs
```

Example 21 (unknown):
```unknown
anndata.AnnData.X
```

Example 22 (unknown):
```unknown
SpatialData
```

Example 23 (unknown):
```unknown
SpatialData
```

Example 24 (unknown):
```unknown
return_annotations
```

Example 25 (unknown):
```unknown
SpatialData
```

Example 26 (unknown):
```unknown
return_annotations
```

Example 27 (unknown):
```unknown
mappingproxy({})
```

Example 28 (unknown):
```unknown
spatialdata.rasterize()
```

Example 29 (unknown):
```unknown
spatialdata.rasterize()
```

Example 30 (unknown):
```unknown
torch.utils.data.Dataset
```

Example 31 (unknown):
```unknown
spatialdata.SpatialData
```

Example 32 (unknown):
```unknown
ImageTilesDataset
```

Example 33 (unknown):
```unknown
ImageTilesDataset.coordinate_systems
```

Example 34 (unknown):
```unknown
ImageTilesDataset.dataset_index
```

Example 35 (unknown):
```unknown
ImageTilesDataset.dataset_table
```

Example 36 (unknown):
```unknown
ImageTilesDataset.dims
```

Example 37 (unknown):
```unknown
ImageTilesDataset.regions
```

Example 38 (unknown):
```unknown
ImageTilesDataset.sdata
```

Example 39 (unknown):
```unknown
ImageTilesDataset.tiles_coords
```

---

## Datasets — spatialdata

**URL:** http://127.0.0.1:9179/en/stable/api/datasets.html

**Contents:**
- Datasets
- Contents
- Datasets#

Convenience small datasets

length (int (default: 512)) – Length of the image/labels.

n_points (int (default: 200)) – Number of points to generate.

n_shapes (int (default: 5)) – Number of max shapes to generate. At most, as if overlapping they will be discarded

extra_coord_system (str | None (default: None)) – Extra coordinate space on top of the standard global coordinate space. Will have only identity transform.

n_channels (int (default: 3)) – Number of channels of the image

: SpatialData object with blobs dataset.

: SpatialData object with blobs dataset.

Return the blobs dataset with the desired element annotated by the table.

name (Literal['blobs_labels', 'blobs_multiscale_labels', 'blobs_circles', 'blobs_polygons', 'blobs_multipolygons']) – Name of the element to annotate. One of “blobs_labels”, “blobs_multiscale_labels”, “blobs_circles”, “blobs_polygons”, “blobs_multipolygons”.

: SpatialData object with the desired element annotated by the table.

: SpatialData object with the desired element annotated by the table.

Transformations utils

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
SpatialData
```

Example 2 (unknown):
```unknown
blobs_annotating_element()
```

Example 3 (unknown):
```unknown
SpatialData
```

Example 4 (unknown):
```unknown
'blobs_labels'
```

Example 5 (unknown):
```unknown
'blobs_multiscale_labels'
```

Example 6 (unknown):
```unknown
'blobs_circles'
```

Example 7 (unknown):
```unknown
'blobs_polygons'
```

Example 8 (unknown):
```unknown
'blobs_multipolygons'
```

Example 9 (unknown):
```unknown
SpatialData
```

Example 10 (unknown):
```unknown
SpatialData
```

Example 11 (unknown):
```unknown
blobs_annotating_element()
```

---

## API — spatialdata

**URL:** http://127.0.0.1:9179/en/stable/api.html

**Contents:**
- API
- API#

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
SpatialData
```

---

## References — spatialdata

**URL:** http://127.0.0.1:9179/en_latest_references.html

**Contents:**
- References
- References#

Luca Marconato, Giovanni Palla, Kevin A. Yamauchi, Isaac Virshup, Elyas Heidari, Tim Treis, Wouter-Michiel Vierdag, Marcella Toth, Sonja Stockhaus, Rahul B. Shrestha, Benjamin Rombaut, Lotte Pollaris, Laurens Lehner, Harald Vöhringer, Ilia Kats, Yvan Saeys, Sinem K. Saka, Wolfgang Huber, Moritz Gerstung, Josh Moore, Fabian J. Theis, and Oliver Stegle. SpatialData: an open and universal data framework for spatial omics. Nature Methods, March 2024. doi:10.1038/s41592-024-02212-x.

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
SpatialData
```

---

## Transformations — spatialdata

**URL:** http://127.0.0.1:9179/en_latest_api_transformations.html

**Contents:**
- Transformations
- Contents
- Transformations#

The transformations that can be defined between elements and coordinate systems in SpatialData.

Base class for all transformations.

This function is to allow to call validate_axes() from this file in multiple places while avoiding circular imports.

Bases: BaseTransformation

This function is to allow to call validate_axes() from this file in multiple places while avoiding circular imports.

Bases: BaseTransformation

Transformation that maps input axes to output axes.

map_axis (dict[str, str]) – Dictionary with keys being the input axes and values the output axes.

This function is to allow to call validate_axes() from this file in multiple places while avoiding circular imports.

Bases: BaseTransformation

This function is to allow to call validate_axes() from this file in multiple places while avoiding circular imports.

Bases: BaseTransformation

This function is to allow to call validate_axes() from this file in multiple places while avoiding circular imports.

Bases: BaseTransformation

This function is to allow to call validate_axes() from this file in multiple places while avoiding circular imports.

Bases: BaseTransformation

This function is to allow to call validate_axes() from this file in multiple places while avoiding circular imports.

Transformations utils

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
SpatialData
```

Example 2 (unknown):
```unknown
BaseTransformation
```

Example 3 (unknown):
```unknown
BaseTransformation.validate_axes()
```

Example 4 (unknown):
```unknown
Identity.validate_axes()
```

Example 5 (unknown):
```unknown
MapAxis.validate_axes()
```

Example 6 (unknown):
```unknown
Translation
```

Example 7 (unknown):
```unknown
Translation.validate_axes()
```

Example 8 (unknown):
```unknown
Scale.validate_axes()
```

Example 9 (unknown):
```unknown
Affine.validate_axes()
```

Example 10 (unknown):
```unknown
Sequence.validate_axes()
```

Example 11 (unknown):
```unknown
SpatialData
```

Example 12 (unknown):
```unknown
BaseTransformation
```

Example 13 (unknown):
```unknown
BaseTransformation
```

Example 14 (unknown):
```unknown
BaseTransformation
```

Example 15 (unknown):
```unknown
BaseTransformation
```

Example 16 (unknown):
```unknown
BaseTransformation
```

Example 17 (unknown):
```unknown
BaseTransformation
```

Example 18 (unknown):
```unknown
BaseTransformation
```

Example 19 (unknown):
```unknown
BaseTransformation.validate_axes()
```

Example 20 (unknown):
```unknown
Identity.validate_axes()
```

Example 21 (unknown):
```unknown
MapAxis.validate_axes()
```

Example 22 (unknown):
```unknown
Translation
```

Example 23 (unknown):
```unknown
Translation.validate_axes()
```

Example 24 (unknown):
```unknown
Scale.validate_axes()
```

Example 25 (unknown):
```unknown
Affine.validate_axes()
```

Example 26 (unknown):
```unknown
Sequence.validate_axes()
```

---

## Integrate/aggregate signals across spatial layers — spatialdata

**URL:** http://127.0.0.1:9179/en_latest_tutorials_notebooks_notebooks_examples_aggregation.html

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
- Further topics#
  - Aggregating data from different locations#
    - Aggregating from var#
    - Aggregation from obs#
    - Aggregation from a GeoDataFrame column#
  - spatialdata.aggregate() (function) vs SpatialData.aggregate() (method)#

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

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
SpatialData
```

Example 2 (unknown):
```unknown
GeoDataFrame
```

Example 3 (unknown):
```unknown
spatialdata.aggregate()
```

Example 4 (unknown):
```unknown
SpatialData.aggregate()
```

Example 5 (unknown):
```unknown
%load_ext autoreload
%autoreload 2

%load_ext jupyter_black
```

Example 6 (python):
```python
import spatialdata
import spatialdata_plot  # noqa: F401
```

Example 7 (python):
```python
sdata = spatialdata.read_zarr("./mouse_liver.zarr")

print(sdata)
```

Example 8 (unknown):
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

Example 9 (python):
```python
import matplotlib.pyplot as plt


def crop(sdata):
    return sdata.query.bounding_box(
        min_coordinate=[2000, 2000], max_coordinate=[3000, 3000], axes=("x", "y"), target_coordinate_system="global"
    )


fig, axs = plt.subplots(ncols=3, figsize=(12, 3))

crop(sdata).pl.render_images("raw_image").pl.show(ax=axs[0])
crop(sdata).pl.render_labels("segmentation_mask").pl.render_shapes(
    "nucleus_boundaries", fill_alpha=0, outline_alpha=1, outline_width=1
).pl.show(ax=axs[1])
crop(sdata).pl.render_points("transcripts").pl.show(ax=axs[2])
```

Example 10 (python):
```python
INFO     Using 'datashader' backend with 'None' as reduction method to speed up plotting. Depending on the         
         reduction method, the value range of the plot might change. Set method to 'matplotlib' do disable this    
         behaviour.
```

Example 11 (unknown):
```unknown
spatialdata.vectorize()
```

Example 12 (unknown):
```unknown
spatialdata.rasterize()
```

Example 13 (unknown):
```unknown
spatialdata.aggregate
```

Example 14 (unknown):
```unknown
spatialdata.SpatialData.aggregate
```

Example 15 (unknown):
```unknown
values_sdata
```

Example 16 (unknown):
```unknown
sdata_im = sdata.aggregate(values="raw_image", by="segmentation_mask", agg_func="mean")
```

Example 17 (unknown):
```unknown
SpatialData
```

Example 18 (unknown):
```unknown
spatialdata-plot
```

Example 19 (unknown):
```unknown
sdata_im["table"].var_names
```

Example 20 (unknown):
```unknown
Index(['channel_0_mean'], dtype='object')
```

Example 21 (python):
```python
fig, axs = plt.subplots(ncols=2, figsize=(8, 3))
crop(sdata).pl.render_images("raw_image", cmap="viridis", channel=0).pl.show(ax=axs[0])
crop(sdata_im).pl.render_labels(color="channel_0_mean", fill_alpha=0.5).pl.show(ax=axs[1])
```

Example 22 (unknown):
```unknown
sdata["transcripts"].compute()
```

Example 23 (unknown):
```unknown
some_genes = sdata["transcripts"].gene.cat.as_known().compute().astype("str").unique()[:20].tolist()
some_genes
```

Example 24 (unknown):
```unknown
['Adgre1',
 'Atp6v0d2',
 'Stab2',
 'Spp1',
 'Igfbp3',
 'Lhx6',
 'Grip1',
 'Cx3cr1',
 'Vsig4',
 'F13a1',
 'Epcam',
 'Spn',
 'Itgb7',
 'Mfap4',
 'Pecam1',
 'Siglech',
 'Cd14',
 'Prox1',
 'Mafb',
 'Myh11']
```

Example 25 (unknown):
```unknown
crop(sdata).pl.render_points(color="gene", groups=some_genes).pl.render_shapes(
    "nucleus_boundaries", fill_alpha=0.6
).pl.show()
```

Example 26 (unknown):
```unknown
sdata_shapes = sdata.aggregate(values="transcripts", by="nucleus_boundaries", value_key="gene", agg_func="count")
sdata_shapes
```

Example 27 (unknown):
```unknown
SpatialData object
├── Shapes
│     └── 'nucleus_boundaries': GeoDataFrame shape: (3375, 1) (2D shapes)
└── Tables
      └── 'table': AnnData (3375, 100)
with coordinate systems:
    ▸ 'global', with elements:
        nucleus_boundaries (Shapes)
```

Example 28 (python):
```python
ax = plt.gca()
crop(sdata).pl.render_points(color="gene", groups="Adgre1").pl.show(ax=ax)
crop(sdata_shapes).pl.render_shapes(color="Adgre1", cmap="viridis", fill_alpha=0.7).pl.show(ax=ax)
```

Example 29 (unknown):
```unknown
GeoDataFrame
```

Example 30 (unknown):
```unknown
get_extent()
```

Example 31 (unknown):
```unknown
ShapesModel.parse()
```

Example 32 (python):
```python
from spatialdata import get_extent

extent = get_extent(sdata)
extent
```

Example 33 (python):
```python
{'y': (np.float64(0.0), np.float64(6432.0)),
 'x': (np.float64(0.0), np.float64(6432.0))}
```

Example 34 (python):
```python
import numpy as np
from geopandas import GeoDataFrame
from shapely.geometry import Polygon
from spatialdata.models import ShapesModel


def make_checkboard_grid(x_min: float, x_max: float, y_min: float, y_max: float, n_cells_x, n_cells_y) -> GeoDataFrame:
    x_cell_size = (x_max - x_min) / n_cells_x
    y_cell_size = (y_max - y_min) / n_cells_y

    grid = []
    for x0 in np.arange(x_min, x_max, x_cell_size):
        for y0 in np.arange(y_min, y_max, y_cell_size):
            cell = Polygon(
                [(x0, y0), (x0 + x_cell_size, y0), (x0 + x_cell_size, y0 + y_cell_size), (x0, y0 + y_cell_size)]
            )
            grid.append(cell)

    grid_gdf = GeoDataFrame(grid, columns=["geometry"])
    return ShapesModel.parse(grid_gdf)
```

Example 35 (unknown):
```unknown
checkboard_grid_gdf = make_checkboard_grid(
    x_min=extent["x"][0].item(),
    x_max=extent["x"][1].item(),
    y_min=extent["y"][0].item(),
    y_max=extent["y"][1].item(),
    n_cells_x=20,
    n_cells_y=20,
)
checkboard_grid_gdf.boundary.plot()
```

Example 36 (unknown):
```unknown
sdata["checkboard_grid"] = checkboard_grid_gdf
```

Example 37 (python):
```python
def make_hexagonal_grid(x_min: float, x_max: float, y_min: float, y_max: float, n_cells_x, n_cells_y) -> GeoDataFrame:
    x_hex_size = (x_max - x_min) / (n_cells_x * 3 / 2)
    y_hex_size = (y_max - y_min) / (n_cells_y * np.sqrt(3))

    grid = []

    for i in range(n_cells_x):
        for j in range(n_cells_y):
            x_offset = i * 3 / 2 * x_hex_size
            y_offset = j * np.sqrt(3) * y_hex_size

            # offset every other column
            if i % 2 == 1:
                y_offset += np.sqrt(3) / 2 * y_hex_size

            # create a hexagon
            hexagon = Polygon(
                [
                    (x_offset, y_offset),
                    (x_offset + x_hex_size / 2, y_offset + np.sqrt(3) / 2 * y_hex_size),
                    (x_offset + x_hex_size * 3 / 2, y_offset + np.sqrt(3) / 2 * y_hex_size),
                    (x_offset + x_hex_size * 2, y_offset),
                    (x_offset + x_hex_size * 3 / 2, y_offset - np.sqrt(3) / 2 * y_hex_size),
                    (x_offset + x_hex_size / 2, y_offset - np.sqrt(3) / 2 * y_hex_size),
                    (x_offset, y_offset),
                ]
            )
            grid.append(hexagon)

    grid_gdf = GeoDataFrame(grid, columns=["geometry"])
    return ShapesModel.parse(grid_gdf)
```

Example 38 (unknown):
```unknown
hexagonal_grid_gdf = make_hexagonal_grid(
    x_min=extent["x"][0],
    x_max=extent["x"][1],
    y_min=extent["y"][0],
    y_max=extent["y"][1],
    n_cells_x=20,
    n_cells_y=20,
)
hexagonal_grid_gdf.boundary.plot()
```

Example 39 (unknown):
```unknown
sdata["hexagonal_grid"] = hexagonal_grid_gdf
```

Example 40 (python):
```python
fig, axs = plt.subplots(1, 2, figsize=(8, 3))
from spatialdata_plot.pl.utils import set_zero_in_cmap_to_transparent

new_cmap = set_zero_in_cmap_to_transparent(cmap="viridis")

(
    sdata.aggregate(values="nucleus_boundaries", by="checkboard_grid", value_key="Adgre1")
    .pl.render_shapes("checkboard_grid", color="Adgre1", cmap=new_cmap)
    .pl.show(ax=axs[0])
)
sdata.pl.render_shapes("nucleus_boundaries", color="Adgre1").pl.show(ax=axs[1])
```

Example 41 (python):
```python
fig, axs = plt.subplots(1, 2, figsize=(8, 3))
from spatialdata_plot.pl.utils import set_zero_in_cmap_to_transparent

new_cmap = set_zero_in_cmap_to_transparent(cmap="viridis")

(
    sdata.aggregate(values="nucleus_boundaries", by="hexagonal_grid", value_key="Adgre1")
    .pl.render_shapes("hexagonal_grid", color="Adgre1", cmap=new_cmap)
    .pl.show(ax=axs[0])
)
sdata.pl.render_shapes("nucleus_boundaries", color="Adgre1").pl.show(ax=axs[1])
```

Example 42 (unknown):
```unknown
aggregate()
```

Example 43 (unknown):
```unknown
aggregate()
```

Example 44 (unknown):
```unknown
GeoDataFrame
```

Example 45 (unknown):
```unknown
DaskDataFrame
```

Example 46 (unknown):
```unknown
sdata["table"].var_names
```

Example 47 (unknown):
```unknown
Index(['Acta2', 'Adamtsl2', 'Adgre1', 'Adgrg6', 'Atp6v0d2', 'Axl', 'C5ar1',
       'Ccr2', 'Ccr7', 'Cd14', 'Cd19', 'Cd207', 'Cd209a', 'Cd36', 'Cd3e',
       'Cd5l', 'Cd79a', 'Cd9', 'Chil3', 'Clec10a', 'Clec4f', 'Clec9a', 'Clic5',
       'Col1a1', 'Colec11', 'Cox6a2', 'Cx3cr1', 'Cxcl12', 'Cyp2e1', 'Dcn',
       'Des', 'Dpt', 'Epcam', 'F13a1', 'Fcgr1', 'Flt3', 'Flt4', 'Fn1', 'Folr2',
       'Gdf15', 'Ghr', 'Gja5', 'Gls2', 'Glul', 'Gpnmb', 'Grip1', 'Hal', 'Hgf',
       'Igfbp3', 'Itgae', 'Itgax', 'Itgb7', 'Krt19', 'Lgr5', 'Lhx6', 'Lilra5',
       'Lpl', 'Lyve1', 'Mafb', 'Marco', 'Mfap4', 'Mgl2', 'Mmp12', 'Mmrn1',
       'Msln', 'Myh11', 'Ncam1', 'Ngfr', 'Nrxn1', 'Olfml3', 'Pck1', 'Pdgfra',
       'Pdgfrb', 'Pecam1', 'Plpp1', 'Prox1', 'Reln', 'Rspo3', 'Sds', 'Sept3',
       'Siglech', 'Sirpa', 'Slc40a1', 'Sox9', 'Spn', 'Spon2', 'Spp1', 'Stab2',
       'Svep1', 'Timd4', 'Tmem119', 'Trem2', 'Upk3b', 'Vsig4', 'Vwf', 'Wnt2',
       'Wnt9b', 'Wt1', 'Xcr1'],
      dtype='object')
```

Example 48 (unknown):
```unknown
sdata.get_annotated_regions(sdata["table"])
```

Example 49 (unknown):
```unknown
'nucleus_boundaries'
```

Example 50 (python):
```python
aggregated = sdata.aggregate(values="nucleus_boundaries", by="hexagonal_grid", value_key="Acta2")
print(aggregated["table"].var_names)
aggregated.pl.render_shapes("hexagonal_grid", color="Acta2", cmap=new_cmap).pl.show()
```

Example 51 (unknown):
```unknown
Index(['Acta2'], dtype='object')
```

Example 52 (unknown):
```unknown
sdata["table"].obs
```

Example 53 (python):
```python
aggregated = sdata.aggregate(values="nucleus_boundaries", by="hexagonal_grid", value_key="annotation")
print(aggregated["table"].var_names)
aggregated.pl.render_shapes("hexagonal_grid", color="Kupffer cells", cmap=new_cmap).pl.show()
```

Example 54 (unknown):
```unknown
Index(['B cells', 'Cholangiocytes', 'Fibroblast', 'Hepatocytes',
       'Kupffer cells', 'LSEC Central', 'LSEC Portal', 'Other immunecells',
       'stellate', 'unknown_celltype'],
      dtype='object')
```

Example 55 (unknown):
```unknown
GeoDataFrame
```

Example 56 (unknown):
```unknown
GeoDataFrame
```

Example 57 (unknown):
```unknown
sdata["nucleus_boundaries"]["area"] = sdata["nucleus_boundaries"].geometry.area
sdata["nucleus_boundaries"]
```

Example 58 (python):
```python
aggregated = sdata.aggregate(values="nucleus_boundaries", by="hexagonal_grid", value_key="area")
print(aggregated["table"].var_names)
aggregated.pl.render_shapes("hexagonal_grid", color="area", cmap=new_cmap).pl.show()
```

Example 59 (unknown):
```unknown
Index(['area'], dtype='object')
```

Example 60 (unknown):
```unknown
spatialdata.aggregate()
```

Example 61 (unknown):
```unknown
SpatialData.aggregate()
```

Example 62 (unknown):
```unknown
aggregate()
```

Example 63 (unknown):
```unknown
SpatialData
```

Example 64 (unknown):
```unknown
values_sdata
```

Example 65 (unknown):
```unknown
res0 = sdata.aggregate(values="nucleus_boundaries", by="hexagonal_grid", value_key="Acta2")
```

Example 66 (python):
```python
from spatialdata import aggregate

res1 = aggregate(
    values_sdata=sdata, by_sdata=sdata, values="nucleus_boundaries", by="hexagonal_grid", value_key="Acta2"
)
```

Example 67 (python):
```python
from spatialdata.testing import assert_spatial_data_objects_are_identical

assert_spatial_data_objects_are_identical(res0, res1)
```

Example 68 (unknown):
```unknown
SpatialElement
```

Example 69 (unknown):
```unknown
hexagonal_grid
```

Example 70 (unknown):
```unknown
aggregate()
```

Example 71 (unknown):
```unknown
SpatialElement
```

Example 72 (unknown):
```unknown
res2 = aggregate(
    values_sdata=sdata,
    values="nucleus_boundaries",
    by=sdata["hexagonal_grid"],
    value_key="Acta2",
)
res2
```

Example 73 (unknown):
```unknown
SpatialData object
├── Shapes
│     └── 'by': GeoDataFrame shape: (400, 1) (2D shapes)
└── Tables
      └── 'table': AnnData (400, 1)
with coordinate systems:
    ▸ 'global', with elements:
        by (Shapes)
```

Example 74 (python):
```python
from anndata.tests.helpers import assert_equal

assert_equal(res0["table"].X, res2["table"].X)
```

Example 75 (unknown):
```unknown
res0["table"].obs
```

Example 76 (unknown):
```unknown
res2["table"].obs
```

Example 77 (unknown):
```unknown
GeoDataFrame
```

Example 78 (unknown):
```unknown
spatialdata.aggregate()
```

Example 79 (unknown):
```unknown
SpatialData.aggregate()
```

---

## Technology focus: 10x Genomics Visium — spatialdata

**URL:** http://127.0.0.1:9179/en/stable/tutorials/notebooks/notebooks/examples/technology_visium.html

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
visium_brain.zarr
```

Example 4 (unknown):
```unknown
visium_zarr_path = "./visium_brain.zarr"
```

Example 5 (python):
```python
import spatialdata as sd
import spatialdata_plot  # noqa: F401

visium_sdata = sd.read_zarr(visium_zarr_path)
visium_sdata
```

Example 6 (unknown):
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

Example 7 (unknown):
```unknown
spatialdata_plot
```

Example 8 (unknown):
```unknown
sd.SpatialData
```

Example 9 (unknown):
```unknown
visium_sdata.pl.render_images().pl.render_shapes().pl.show("ST8059050")
```

Example 10 (unknown):
```unknown
INFO     Rasterizing image for faster rendering.
INFO     Rasterizing image for faster rendering.
```

Example 11 (unknown):
```unknown
SpatialData
```

Example 12 (unknown):
```unknown
anndata.AnnData
```

Example 13 (unknown):
```unknown
SpatialData
```

Example 14 (unknown):
```unknown
visium_sdata["table"].to_df().sum(axis=0).sort_values(ascending=False).head(10)
# We will select some of the highly expressed genes for this example
```

Example 15 (unknown):
```unknown
mt-Co3     3292649.0
mt-Co1     3061428.0
mt-Atp6    2124067.0
mt-Co2     2110283.0
mt-Cytb    1288126.0
mt-Nd4     1073436.0
mt-Nd1     1073275.0
Ttr         832128.0
Fth1        828627.0
mt-Nd2      755237.0
dtype: float32
```

Example 16 (unknown):
```unknown
visium_sdata["table"].obs.head(3)
```

Example 17 (unknown):
```unknown
(
    visium_sdata.pl.render_images(elements="ST8059050_hires_image")
    .pl.render_shapes(elements="ST8059050", color="mt-Co3")
    .pl.show()
)
```

Example 18 (unknown):
```unknown
INFO     Dropping coordinate system 'ST8059052' since it doesn't have relevant elements.                           
INFO     Dropping coordinate system 'ST8059048' since it doesn't have relevant elements.                           
INFO     Rasterizing image for faster rendering.
```

Example 19 (unknown):
```unknown
spatialdata_plot
```

Example 20 (python):
```python
import matplotlib.pyplot as plt

fig, axs = plt.subplots(ncols=3, nrows=1, figsize=(12, 3))

visium_sdata.pl.render_shapes(elements="ST8059050", color="mt-Co1").pl.show(ax=axs[0], title="mt-Co1")

visium_sdata.pl.render_shapes(elements="ST8059050", color="Fth1").pl.show(ax=axs[1], title="Fth1")

visium_sdata.pl.render_shapes(elements="ST8059050", color="Ttr").pl.show(ax=axs[2], title="Ttr")

plt.tight_layout()
```

Example 21 (unknown):
```unknown
INFO     Dropping coordinate system 'ST8059052' since it doesn't have relevant elements.                           
INFO     Dropping coordinate system 'ST8059048' since it doesn't have relevant elements.
INFO     Dropping coordinate system 'ST8059052' since it doesn't have relevant elements.                           
INFO     Dropping coordinate system 'ST8059048' since it doesn't have relevant elements.
INFO     Dropping coordinate system 'ST8059052' since it doesn't have relevant elements.                           
INFO     Dropping coordinate system 'ST8059048' since it doesn't have relevant elements.
```

Example 22 (unknown):
```unknown
# fmt: off

%load_ext watermark
# fmt: on
```

Example 23 (python):
```python
%watermark -v -m -p timeit,warnings,dask,datashader,matplotlib,numpy,pandas,scanpy,spatialdata,spatialdata_plot,geopandas,shapely
```

Example 24 (python):
```python
Python implementation: CPython
Python version       : 3.11.10
IPython version      : 8.27.0

timeit          : unknown
warnings        : unknown
dask            : 2024.9.0
datashader      : 0.16.3
matplotlib      : 3.9.2
numpy           : 1.26.4
pandas          : 2.2.3
scanpy          : 1.10.3
spatialdata     : 0.2.2
spatialdata_plot: 0.2.7
geopandas       : 1.0.1
shapely         : 2.0.6

Compiler    : GCC 13.3.0
OS          : Linux
Release     : 5.14.0-427.35.1.el9_4.x86_64
Machine     : x86_64
Processor   : x86_64
CPU cores   : 96
Architecture: 64bit
```

---

## Models utils — spatialdata

**URL:** http://127.0.0.1:9179/en_latest_api_models_utils.html

**Contents:**
- Models utils
- Contents
- Models utils#

Get the model for the given element.

e (DataArray | DataTree | GeoDataFrame | DataFrame) – The element.

type[Image2DModel] | type[Image3DModel] | type[Labels2DModel] | type[Labels3DModel] | type[PointsModel] | type[ShapesModel] | type[TableModel]

: The SpatialData model.

: The SpatialData model.

Represent a PEP 604 union type

Get the dimensions of a SpatialElement.

e (DataArray | DataTree | GeoDataFrame | DataFrame) – SpatialElement

: Dimensions of the SpatialElement (e.g. (“z”, “y”, “x”))

: Dimensions of the SpatialElement (e.g. (“z”, “y”, “x”))

Get the spatial axes of interest.

axes (tuple[str, ...]) – Should be a subset of [‘x’, ‘y’, ‘z’, ‘c’]

: The spatial axes, i.e. the input axes but without ‘c’

: The spatial axes, i.e. the input axes but without ‘c’

Convert a GeoDataFrame which represents 2D or 3D points to a Dask DataFrame that passes the schema validation.

gdf (GeoDataFrame) – GeoDataFrame with a geometry column that contains 2D or 3D points.

: The Dask DataFrame converted from the GeoDataFrame. The Dask DataFrame passes the schema validation.

: The Dask DataFrame converted from the GeoDataFrame. The Dask DataFrame passes the schema validation.

The returned Dask DataFrame gets the ‘x’ and ‘y’ columns from the geometry column, and eventually the ‘z’ column (and the rest of the columns), from the remaining columns of the GeoDataFrame.

Convert a Dask DataFrame to a GeoDataFrame.

points (DataFrame) – Dask DataFrame with columns “x” and “y”. Eventually, it can contain a column “z” that will be not included in the geometry column.

: The GeoDataFrame with the geometry column constructed from the “x” and “y” columns and, if present, the rest of the columns.

: The GeoDataFrame with the geometry column constructed from the “x” and “y” columns and, if present, the rest of the columns.

The “z” column is not included in the geometry column because it is not supported by GeoPandas. The resulting GeoDataFrame does not currenlty passes the validation of the SpatialData models. In fact currently points need to be saved as a Dask DataFrame. We will be restructuring the models to allow for GeoDataFrames soon.

Get channels from data for an image element (both single and multiscale).

data (Any) – data to get channels from

For multiscale images, the channels are validated to be consistent across scales.

Set the channel names for a image SpatialElement in the SpatialData object.

element (DataArray | DataTree) – The image SpatialElement or parsed ImageModel.

channel_names (str | list[str]) – The channel names to be assigned to the c dimension of the image SpatialElement.

: The image SpatialElement or parsed ImageModel with the channel names set to the c dimension.

: The image SpatialElement or parsed ImageModel with the channel names set to the c dimension.

Force the geometries of a shapes object GeoDataFrame to be 2D by modifying the geometries in place.

Geopandas introduced a method called force_2d() to drop the z dimension. Unfortunately, this feature, as of geopandas == 0.14.3, is still not released. Similarly, the recently released shapely >= 2.0.3 implemented force_2d(), but currently there are installation errors.

A similar function has been developed in When .force_2d()

gdf (GeoDataFrame) – GeoDataFrame with 2D or 3D geometries

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
SpatialData
```

Example 2 (unknown):
```unknown
get_model()
```

Example 3 (unknown):
```unknown
SpatialElement
```

Example 4 (unknown):
```unknown
get_axes_names()
```

Example 5 (unknown):
```unknown
get_spatial_axes()
```

Example 6 (unknown):
```unknown
points_geopandas_to_dask_dataframe()
```

Example 7 (unknown):
```unknown
points_dask_dataframe_to_geopandas()
```

Example 8 (unknown):
```unknown
get_channel_names()
```

Example 9 (unknown):
```unknown
set_channel_names()
```

Example 10 (unknown):
```unknown
GeoDataFrame
```

Example 11 (unknown):
```unknown
Image2DModel
```

Example 12 (unknown):
```unknown
Image3DModel
```

Example 13 (unknown):
```unknown
Labels2DModel
```

Example 14 (unknown):
```unknown
Labels3DModel
```

Example 15 (unknown):
```unknown
PointsModel
```

Example 16 (unknown):
```unknown
ShapesModel
```

Example 17 (unknown):
```unknown
GeoDataFrame
```

Example 18 (unknown):
```unknown
GeoDataFrame
```

Example 19 (unknown):
```unknown
GeoDataFrame
```

Example 20 (unknown):
```unknown
SpatialElement
```

Example 21 (unknown):
```unknown
SpatialData
```

Example 22 (unknown):
```unknown
SpatialElement
```

Example 23 (unknown):
```unknown
SpatialElement
```

Example 24 (unknown):
```unknown
SpatialElement
```

Example 25 (unknown):
```unknown
.force_2d()
```

Example 26 (unknown):
```unknown
GeoDataFrame
```

Example 27 (unknown):
```unknown
get_model()
```

Example 28 (unknown):
```unknown
SpatialElement
```

Example 29 (unknown):
```unknown
get_axes_names()
```

Example 30 (unknown):
```unknown
get_spatial_axes()
```

Example 31 (unknown):
```unknown
points_geopandas_to_dask_dataframe()
```

Example 32 (unknown):
```unknown
points_dask_dataframe_to_geopandas()
```

Example 33 (unknown):
```unknown
get_channel_names()
```

Example 34 (unknown):
```unknown
set_channel_names()
```

---

## References — spatialdata

**URL:** http://127.0.0.1:9179/en/stable/references.html

**Contents:**
- References
- References#

Luca Marconato, Giovanni Palla, Kevin A. Yamauchi, Isaac Virshup, Elyas Heidari, Tim Treis, Wouter-Michiel Vierdag, Marcella Toth, Sonja Stockhaus, Rahul B. Shrestha, Benjamin Rombaut, Lotte Pollaris, Laurens Lehner, Harald Vöhringer, Ilia Kats, Yvan Saeys, Sinem K. Saka, Wolfgang Huber, Moritz Gerstung, Josh Moore, Fabian J. Theis, and Oliver Stegle. SpatialData: an open and universal data framework for spatial omics. Nature Methods, March 2024. doi:10.1038/s41592-024-02212-x.

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
SpatialData
```

---

## Data formats (advanced) — spatialdata

**URL:** http://127.0.0.1:9179/en_latest_api_data_formats.html

**Contents:**
- Data formats (advanced)
- Contents
- Data formats (advanced)#

The SpatialData format is defined as a set of versioned subclasses of ome_zarr.format.Format, one per type of element. The spatialdata.SpatialDataFormatType is a union type encompassing the possible valid formats. These format subclasses are useful to ensure backward compatibility whenever a major version change is introduced. We also provide pointers to the latest format.

alias of RasterFormatV03

Bases: FormatV04, CoordinateMixinV01

Formatter for raster data.

Not ideal. Stores should remain hidden “dimension_separator” is specified at array creation time

FsspecStore | LocalStore

Validates that a list of dicts contains a ‘scale’ transformation

Raises ValueError if no ‘scale’ found or doesn’t match ndim.

ndim (int) – Number of image dimensions.

alias of ShapesFormatV03

Formatter for shapes.

Not ideal. Stores should remain hidden “dimension_separator” is specified at array creation time

FsspecStore | LocalStore

Validates that a list of dicts contains a ‘scale’ transformation

Raises ValueError if no ‘scale’ found or doesn’t match ndim.

ndim (int) – Number of image dimensions.

Formatter for shapes.

Not ideal. Stores should remain hidden “dimension_separator” is specified at array creation time

FsspecStore | LocalStore

Validates that a list of dicts contains a ‘scale’ transformation

Raises ValueError if no ‘scale’ found or doesn’t match ndim.

ndim (int) – Number of image dimensions.

alias of PointsFormatV02

Bases: FormatV04, PointsAttrsMixinV01

Formatter for points.

Not ideal. Stores should remain hidden “dimension_separator” is specified at array creation time

FsspecStore | LocalStore

Validates that a list of dicts contains a ‘scale’ transformation

Raises ValueError if no ‘scale’ found or doesn’t match ndim.

ndim (int) – Number of image dimensions.

alias of TablesFormatV02

Formatter for the table.

Not ideal. Stores should remain hidden “dimension_separator” is specified at array creation time

FsspecStore | LocalStore

Validates that a list of dicts contains a ‘scale’ transformation

Raises ValueError if no ‘scale’ found or doesn’t match ndim.

ndim (int) – Number of image dimensions.

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
SpatialData
```

Example 2 (unknown):
```unknown
CurrentRasterFormat
```

Example 3 (unknown):
```unknown
RasterFormatV01
```

Example 4 (unknown):
```unknown
RasterFormatV01.init_store()
```

Example 5 (unknown):
```unknown
RasterFormatV01.validate_coordinate_transformations()
```

Example 6 (unknown):
```unknown
CurrentShapesFormat
```

Example 7 (unknown):
```unknown
ShapesFormatV01
```

Example 8 (unknown):
```unknown
ShapesFormatV01.init_store()
```

Example 9 (unknown):
```unknown
ShapesFormatV01.validate_coordinate_transformations()
```

Example 10 (unknown):
```unknown
ShapesFormatV02
```

Example 11 (unknown):
```unknown
ShapesFormatV02.init_store()
```

Example 12 (unknown):
```unknown
ShapesFormatV02.validate_coordinate_transformations()
```

Example 13 (unknown):
```unknown
CurrentPointsFormat
```

Example 14 (unknown):
```unknown
PointsFormatV01
```

Example 15 (unknown):
```unknown
PointsFormatV01.init_store()
```

Example 16 (unknown):
```unknown
PointsFormatV01.validate_coordinate_transformations()
```

Example 17 (unknown):
```unknown
CurrentTablesFormat
```

Example 18 (unknown):
```unknown
TablesFormatV01
```

Example 19 (unknown):
```unknown
TablesFormatV01.init_store()
```

Example 20 (unknown):
```unknown
TablesFormatV01.validate_coordinate_transformations()
```

Example 21 (unknown):
```unknown
ome_zarr.format.Format
```

Example 22 (unknown):
```unknown
spatialdata.SpatialDataFormatType
```

Example 23 (unknown):
```unknown
RasterFormatV03
```

Example 24 (unknown):
```unknown
CoordinateMixinV01
```

Example 25 (unknown):
```unknown
FsspecStore
```

Example 26 (unknown):
```unknown
ShapesFormatV03
```

Example 27 (unknown):
```unknown
FsspecStore
```

Example 28 (unknown):
```unknown
FsspecStore
```

Example 29 (unknown):
```unknown
PointsFormatV02
```

Example 30 (unknown):
```unknown
PointsAttrsMixinV01
```

Example 31 (unknown):
```unknown
FsspecStore
```

Example 32 (unknown):
```unknown
TablesFormatV02
```

Example 33 (unknown):
```unknown
FsspecStore
```

Example 34 (unknown):
```unknown
CurrentRasterFormat
```

Example 35 (unknown):
```unknown
RasterFormatV01
```

Example 36 (unknown):
```unknown
RasterFormatV01.init_store()
```

Example 37 (unknown):
```unknown
RasterFormatV01.validate_coordinate_transformations()
```

Example 38 (unknown):
```unknown
CurrentShapesFormat
```

Example 39 (unknown):
```unknown
ShapesFormatV01
```

Example 40 (unknown):
```unknown
ShapesFormatV01.init_store()
```

Example 41 (unknown):
```unknown
ShapesFormatV01.validate_coordinate_transformations()
```

Example 42 (unknown):
```unknown
ShapesFormatV02
```

Example 43 (unknown):
```unknown
ShapesFormatV02.init_store()
```

Example 44 (unknown):
```unknown
ShapesFormatV02.validate_coordinate_transformations()
```

Example 45 (unknown):
```unknown
CurrentPointsFormat
```

Example 46 (unknown):
```unknown
PointsFormatV01
```

Example 47 (unknown):
```unknown
PointsFormatV01.init_store()
```

Example 48 (unknown):
```unknown
PointsFormatV01.validate_coordinate_transformations()
```

Example 49 (unknown):
```unknown
CurrentTablesFormat
```

Example 50 (unknown):
```unknown
TablesFormatV01
```

Example 51 (unknown):
```unknown
TablesFormatV01.init_store()
```

Example 52 (unknown):
```unknown
TablesFormatV01.validate_coordinate_transformations()
```

---

## Technology focus: 10x Genomics Visium — spatialdata

**URL:** http://127.0.0.1:9179/en_latest_tutorials_notebooks_notebooks_examples_technology_visium.html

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
visium_brain.zarr
```

Example 4 (unknown):
```unknown
visium_zarr_path = "./visium_brain.zarr"
```

Example 5 (python):
```python
import spatialdata as sd
import spatialdata_plot  # noqa: F401

visium_sdata = sd.read_zarr(visium_zarr_path)
visium_sdata
```

Example 6 (unknown):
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

Example 7 (unknown):
```unknown
spatialdata_plot
```

Example 8 (unknown):
```unknown
sd.SpatialData
```

Example 9 (unknown):
```unknown
visium_sdata.pl.render_images().pl.render_shapes().pl.show("ST8059050")
```

Example 10 (unknown):
```unknown
INFO     Rasterizing image for faster rendering.
INFO     Rasterizing image for faster rendering.
```

Example 11 (unknown):
```unknown
SpatialData
```

Example 12 (unknown):
```unknown
anndata.AnnData
```

Example 13 (unknown):
```unknown
SpatialData
```

Example 14 (unknown):
```unknown
visium_sdata["table"].to_df().sum(axis=0).sort_values(ascending=False).head(10)
# We will select some of the highly expressed genes for this example
```

Example 15 (unknown):
```unknown
mt-Co3     3292649.0
mt-Co1     3061428.0
mt-Atp6    2124067.0
mt-Co2     2110283.0
mt-Cytb    1288126.0
mt-Nd4     1073436.0
mt-Nd1     1073275.0
Ttr         832128.0
Fth1        828627.0
mt-Nd2      755237.0
dtype: float32
```

Example 16 (unknown):
```unknown
visium_sdata["table"].obs.head(3)
```

Example 17 (unknown):
```unknown
(
    visium_sdata.pl.render_images(elements="ST8059050_hires_image")
    .pl.render_shapes(elements="ST8059050", color="mt-Co3")
    .pl.show()
)
```

Example 18 (unknown):
```unknown
INFO     Dropping coordinate system 'ST8059052' since it doesn't have relevant elements.                           
INFO     Dropping coordinate system 'ST8059048' since it doesn't have relevant elements.                           
INFO     Rasterizing image for faster rendering.
```

Example 19 (unknown):
```unknown
spatialdata_plot
```

Example 20 (python):
```python
import matplotlib.pyplot as plt

fig, axs = plt.subplots(ncols=3, nrows=1, figsize=(12, 3))

visium_sdata.pl.render_shapes(elements="ST8059050", color="mt-Co1").pl.show(ax=axs[0], title="mt-Co1")

visium_sdata.pl.render_shapes(elements="ST8059050", color="Fth1").pl.show(ax=axs[1], title="Fth1")

visium_sdata.pl.render_shapes(elements="ST8059050", color="Ttr").pl.show(ax=axs[2], title="Ttr")

plt.tight_layout()
```

Example 21 (unknown):
```unknown
INFO     Dropping coordinate system 'ST8059052' since it doesn't have relevant elements.                           
INFO     Dropping coordinate system 'ST8059048' since it doesn't have relevant elements.
INFO     Dropping coordinate system 'ST8059052' since it doesn't have relevant elements.                           
INFO     Dropping coordinate system 'ST8059048' since it doesn't have relevant elements.
INFO     Dropping coordinate system 'ST8059052' since it doesn't have relevant elements.                           
INFO     Dropping coordinate system 'ST8059048' since it doesn't have relevant elements.
```

Example 22 (unknown):
```unknown
# fmt: off

%load_ext watermark
# fmt: on
```

Example 23 (python):
```python
%watermark -v -m -p timeit,warnings,dask,datashader,matplotlib,numpy,pandas,scanpy,spatialdata,spatialdata_plot,geopandas,shapely
```

Example 24 (python):
```python
Python implementation: CPython
Python version       : 3.11.10
IPython version      : 8.27.0

timeit          : unknown
warnings        : unknown
dask            : 2024.9.0
datashader      : 0.16.3
matplotlib      : 3.9.2
numpy           : 1.26.4
pandas          : 2.2.3
scanpy          : 1.10.3
spatialdata     : 0.2.2
spatialdata_plot: 0.2.7
geopandas       : 1.0.1
shapely         : 2.0.6

Compiler    : GCC 13.3.0
OS          : Linux
Release     : 5.14.0-427.35.1.el9_4.x86_64
Machine     : x86_64
Processor   : x86_64
CPU cores   : 96
Architecture: 64bit
```

---

## Intro to SpatialData — spatialdata

**URL:** http://127.0.0.1:9179/en/stable/tutorials/notebooks/notebooks/examples/intro.html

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
- Spatial Querying and Subsetting#
  - Saving SpatialData Objects#
  - Saving new elements#
- Next Steps#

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
spatialdata-plot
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

Example 11 (unknown):
```unknown
SpatialElement
```

Example 12 (unknown):
```unknown
SpatialElements
```

Example 13 (unknown):
```unknown
SpatialElements
```

Example 14 (python):
```python
import spatialdata as sd
import spatialdata_plot  # noqa: F401
```

Example 15 (unknown):
```unknown
SpatialData
```

Example 16 (unknown):
```unknown
SpatialData
```

Example 17 (unknown):
```unknown
spatialdata-io
```

Example 18 (unknown):
```unknown
SpatialData
```

Example 19 (unknown):
```unknown
spatialdata
```

Example 20 (unknown):
```unknown
SpatialData
```

Example 21 (unknown):
```unknown
SpatialData
```

Example 22 (unknown):
```unknown
data_path = "mouse_liver.zarr"
sdata = sd.read_zarr(data_path)
sdata
```

Example 23 (unknown):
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

Example 24 (unknown):
```unknown
SpatialData
```

Example 25 (unknown):
```unknown
xarray.DataArray
```

Example 26 (unknown):
```unknown
xarray.DataTree
```

Example 27 (unknown):
```unknown
xarray.DataArray
```

Example 28 (unknown):
```unknown
xarray.DataTree
```

Example 29 (unknown):
```unknown
dask.DataFrame
```

Example 30 (unknown):
```unknown
pandas.DataFrame
```

Example 31 (unknown):
```unknown
geopandas.GeoDataFrame
```

Example 32 (unknown):
```unknown
anndata.AnnData
```

Example 33 (unknown):
```unknown
xarray.DataArray
```

Example 34 (unknown):
```unknown
xarray.DataTree
```

Example 35 (unknown):
```unknown
sdata["raw_image"]
```

Example 36 (unknown):
```unknown
<xarray.DatasetView> Size: 0B
Dimensions:  ()
Data variables:
    *empty*
```

Example 37 (python):
```python
<xarray.DatasetView> Size: 83MB
Dimensions:  (c: 1, y: 6432, x: 6432)
Coordinates:
  * c        (c) int64 8B 0
  * y        (y) float64 51kB 0.5 1.5 2.5 3.5 ... 6.43e+03 6.43e+03 6.432e+03
  * x        (x) float64 51kB 0.5 1.5 2.5 3.5 ... 6.43e+03 6.43e+03 6.432e+03
Data variables:
    image    (c, y, x) uint16 83MB dask.array<chunksize=(1, 256, 256), meta=np.ndarray>
```

Example 38 (unknown):
```unknown
array([5.0000e-01, 1.5000e+00, 2.5000e+00, ..., 6.4295e+03, 6.4305e+03,
       6.4315e+03])
```

Example 39 (unknown):
```unknown
array([5.0000e-01, 1.5000e+00, 2.5000e+00, ..., 6.4295e+03, 6.4305e+03,
       6.4315e+03])
```

Example 40 (python):
```python
<xarray.DatasetView> Size: 5MB
Dimensions:  (c: 1, y: 1608, x: 1608)
Coordinates:
  * c        (c) int64 8B 0
  * y        (y) float64 13kB 2.0 6.0 10.0 14.0 ... 6.422e+03 6.426e+03 6.43e+03
  * x        (x) float64 13kB 2.0 6.0 10.0 14.0 ... 6.422e+03 6.426e+03 6.43e+03
Data variables:
    image    (c, y, x) uint16 5MB dask.array<chunksize=(1, 256, 256), meta=np.ndarray>
```

Example 41 (unknown):
```unknown
array([2.000e+00, 6.000e+00, 1.000e+01, ..., 6.422e+03, 6.426e+03, 6.430e+03])
```

Example 42 (unknown):
```unknown
array([2.000e+00, 6.000e+00, 1.000e+01, ..., 6.422e+03, 6.426e+03, 6.430e+03])
```

Example 43 (unknown):
```unknown
get_pyramid_levels
```

Example 44 (unknown):
```unknown
sd.get_pyramid_levels(sdata["raw_image"], n=0)
```

Example 45 (unknown):
```unknown
<xarray.DataArray 'image' (c: 1, y: 6432, x: 6432)> Size: 83MB
dask.array<from-zarr, shape=(1, 6432, 6432), dtype=uint16, chunksize=(1, 256, 256), chunktype=numpy.ndarray>
Coordinates:
  * c        (c) int64 8B 0
  * y        (y) float64 51kB 0.5 1.5 2.5 3.5 ... 6.43e+03 6.43e+03 6.432e+03
  * x        (x) float64 51kB 0.5 1.5 2.5 3.5 ... 6.43e+03 6.43e+03 6.432e+03
Attributes:
    transform:  {'global': Identity }
```

Example 46 (unknown):
```unknown
array([5.0000e-01, 1.5000e+00, 2.5000e+00, ..., 6.4295e+03, 6.4305e+03,
       6.4315e+03])
```

Example 47 (unknown):
```unknown
array([5.0000e-01, 1.5000e+00, 2.5000e+00, ..., 6.4295e+03, 6.4305e+03,
       6.4315e+03])
```

Example 48 (unknown):
```unknown
PandasIndex(Index([0], dtype='int64', name='c'))
```

Example 49 (unknown):
```unknown
PandasIndex(Index([   0.5,    1.5,    2.5,    3.5,    4.5,    5.5,    6.5,    7.5,    8.5,
          9.5,
       ...
       6422.5, 6423.5, 6424.5, 6425.5, 6426.5, 6427.5, 6428.5, 6429.5, 6430.5,
       6431.5],
      dtype='float64', name='y', length=6432))
```

Example 50 (unknown):
```unknown
PandasIndex(Index([   0.5,    1.5,    2.5,    3.5,    4.5,    5.5,    6.5,    7.5,    8.5,
          9.5,
       ...
       6422.5, 6423.5, 6424.5, 6425.5, 6426.5, 6427.5, 6428.5, 6429.5, 6430.5,
       6431.5],
      dtype='float64', name='x', length=6432))
```

Example 51 (unknown):
```unknown
SpatialData
```

Example 52 (unknown):
```unknown
sd.models.get_axes_names(sdata["raw_image"])
```

Example 53 (unknown):
```unknown
('c', 'y', 'x')
```

Example 54 (unknown):
```unknown
sd.models.get_channel_names(sdata["raw_image"])
```

Example 55 (python):
```python
[np.int64(0)]
```

Example 56 (unknown):
```unknown
spatialdata-plot
```

Example 57 (unknown):
```unknown
sdata.pl.render_images("raw_image", cmap="gray").pl.show()
```

Example 58 (unknown):
```unknown
dask.DataFrame
```

Example 59 (unknown):
```unknown
pandas.DataFrame
```

Example 60 (unknown):
```unknown
rasterize()
```

Example 61 (unknown):
```unknown
sdata["transcripts"]
```

Example 62 (unknown):
```unknown
dask.DataFrame
```

Example 63 (unknown):
```unknown
pandas.DataFrame
```

Example 64 (unknown):
```unknown
sdata["transcripts"].compute()
```

Example 65 (unknown):
```unknown
sdata.pl.render_points("transcripts").pl.show()
```

Example 66 (python):
```python
INFO     Using 'datashader' backend with 'None' as reduction method to speed up plotting. Depending on the         
         reduction method, the value range of the plot might change. Set method to 'matplotlib' do disable this    
         behaviour.
```

Example 67 (unknown):
```unknown
sdata.pl.render_points("transcripts", color="gene", groups="Vwf", palette="red").pl.show()
```

Example 68 (unknown):
```unknown
geopandas.GeoDataFrame
```

Example 69 (unknown):
```unknown
geopandas.GeoDataFrame
```

Example 70 (unknown):
```unknown
sdata["nucleus_boundaries"]
```

Example 71 (unknown):
```unknown
sdata.pl.render_shapes("nucleus_boundaries").pl.show()
```

Example 72 (unknown):
```unknown
anndata.AnnData
```

Example 73 (unknown):
```unknown
sdata['table']
```

Example 74 (unknown):
```unknown
sdata["table"]
```

Example 75 (unknown):
```unknown
AnnData object with n_obs × n_vars = 3375 × 99
    obs: 'cell_ID', 'fov_labels', 'annotation'
    uns: 'annotation_colors', 'spatialdata_attrs'
    obsm: 'spatial'
```

Example 76 (unknown):
```unknown
sdata.pl.render_shapes("nucleus_boundaries", color="Hal").pl.show()
```

Example 77 (unknown):
```unknown
sdata.pl.render_shapes("nucleus_boundaries", color="annotation").pl.show()
```

Example 78 (unknown):
```unknown
(
    sdata.pl.render_shapes(
        "nucleus_boundaries",
        color="annotation",
        outline_alpha=1.0,
        outline_width=0.5,
    )
    .pl.render_points(
        "transcripts",
        color="gene",
        groups="Vwf",
        palette="cyan",
    )
    .pl.render_points(
        "transcripts",
        color="gene",
        groups="Clec4f",
        palette="magenta",
    )
    .pl.show(figsize=(8, 8))
)
```

Example 79 (unknown):
```unknown
SpatialData
```

Example 80 (unknown):
```unknown
sd.get_extent(sdata)
```

Example 81 (python):
```python
{'y': (np.float64(0.0), np.float64(6432.0)),
 'x': (np.float64(0.0), np.float64(6432.0))}
```

Example 82 (unknown):
```unknown
crop_sdata1 = sd.bounding_box_query(
    sdata, axes=("y", "x"), min_coordinate=[1000, 1000], max_coordinate=[2000, 2000], target_coordinate_system="global"
)
crop_sdata1
```

Example 83 (unknown):
```unknown
SpatialData object
├── Images
│     └── 'raw_image': DataTree[cyx] (1, 1000, 1000), (1, 250, 250)
├── Labels
│     └── 'segmentation_mask': DataArray[yx] (1000, 1000)
├── Points
│     └── 'transcripts': DataFrame with shape: (<Delayed>, 3) (2D points)
├── Shapes
│     └── 'nucleus_boundaries': GeoDataFrame shape: (96, 1) (2D shapes)
└── Tables
      └── 'table': AnnData (96, 99)
with coordinate systems:
    ▸ 'global', with elements:
        raw_image (Images), segmentation_mask (Labels), transcripts (Points), nucleus_boundaries (Shapes)
```

Example 84 (unknown):
```unknown
crop_sdata1.pl.render_shapes("nucleus_boundaries", color="annotation").pl.show()
```

Example 85 (unknown):
```unknown
shapely.Polygon
```

Example 86 (python):
```python
from shapely import Polygon

polygon = Polygon([(1000, 1000), (1500, 1000), (2000, 1500), (1500, 2000)])
crop_sdata2 = sd.polygon_query(sdata, polygon, target_coordinate_system="global")
crop_sdata2
```

Example 87 (unknown):
```unknown
SpatialData object
├── Images
│     └── 'raw_image': DataTree[cyx] (1, 1000, 1000), (1, 250, 250)
├── Labels
│     └── 'segmentation_mask': DataArray[yx] (1000, 1000)
├── Points
│     └── 'transcripts': DataFrame with shape: (<Delayed>, 3) (2D points)
├── Shapes
│     └── 'nucleus_boundaries': GeoDataFrame shape: (45, 1) (2D shapes)
└── Tables
      └── 'table': AnnData (45, 99)
with coordinate systems:
    ▸ 'global', with elements:
        raw_image (Images), segmentation_mask (Labels), transcripts (Points), nucleus_boundaries (Shapes)
```

Example 88 (unknown):
```unknown
crop_sdata2.pl.render_shapes("nucleus_boundaries", color="annotation").pl.show()
```

Example 89 (unknown):
```unknown
SpatialData
```

Example 90 (unknown):
```unknown
SpatialData
```

Example 91 (unknown):
```unknown
SpatialData
```

Example 92 (python):
```python
from pathlib import Path
from tempfile import TemporaryDirectory

tmpdir = TemporaryDirectory()
crop_sdata2.write(Path(tmpdir.name) / "crop.zarr")
```

Example 93 (python):
```python
INFO     The SpatialData object is not self-contained (i.e. it contains some elements that are Dask-backed from    
         locations outside /tmp/tmppc7yy78v/crop.zarr). Please see the documentation of `is_self_contained()` to   
         understand the implications of working with SpatialData objects that are not self-contained.              
INFO     The Zarr backing store has been changed from None the new file path: /tmp/tmppc7yy78v/crop.zarr
```

Example 94 (unknown):
```unknown
SpatialData
```

Example 95 (unknown):
```unknown
cell_types = sd.get_values("annotation", crop_sdata2["table"])["annotation"]
```

Example 96 (unknown):
```unknown
crop_sdata2["cholangiocytes"] = crop_sdata2["nucleus_boundaries"][cell_types == "Cholangiocytes"]
```

Example 97 (unknown):
```unknown
crop_sdata2.pl.render_shapes("cholangiocytes").pl.show()
```

Example 98 (unknown):
```unknown
crop_sdata2.write_element()
```

Example 99 (unknown):
```unknown
crop_sdata2.write_element("cholangiocytes")
```

Example 100 (unknown):
```unknown
tmpdir.cleanup()
```

Example 101 (unknown):
```unknown
SpatialData
```

Example 102 (unknown):
```unknown
SpatialData
```

Example 103 (unknown):
```unknown
SpatialData
```

Example 104 (unknown):
```unknown
SpatialData
```

---

## Data formats (advanced) — spatialdata

**URL:** http://127.0.0.1:9179/en/stable/api/data_formats.html

**Contents:**
- Data formats (advanced)
- Contents
- Data formats (advanced)#

The SpatialData format is defined as a set of versioned subclasses of ome_zarr.format.Format, one per type of element. The spatialdata.SpatialDataFormatType is a union type encompassing the possible valid formats. These format subclasses are useful to ensure backward compatibility whenever a major version change is introduced. We also provide pointers to the latest format.

alias of RasterFormatV03

Bases: FormatV04, CoordinateMixinV01

Formatter for raster data.

Not ideal. Stores should remain hidden “dimension_separator” is specified at array creation time

FsspecStore | LocalStore

Validates that a list of dicts contains a ‘scale’ transformation

Raises ValueError if no ‘scale’ found or doesn’t match ndim.

ndim (int) – Number of image dimensions.

alias of ShapesFormatV03

Formatter for shapes.

Not ideal. Stores should remain hidden “dimension_separator” is specified at array creation time

FsspecStore | LocalStore

Validates that a list of dicts contains a ‘scale’ transformation

Raises ValueError if no ‘scale’ found or doesn’t match ndim.

ndim (int) – Number of image dimensions.

Formatter for shapes.

Not ideal. Stores should remain hidden “dimension_separator” is specified at array creation time

FsspecStore | LocalStore

Validates that a list of dicts contains a ‘scale’ transformation

Raises ValueError if no ‘scale’ found or doesn’t match ndim.

ndim (int) – Number of image dimensions.

alias of PointsFormatV02

Bases: FormatV04, PointsAttrsMixinV01

Formatter for points.

Not ideal. Stores should remain hidden “dimension_separator” is specified at array creation time

FsspecStore | LocalStore

Validates that a list of dicts contains a ‘scale’ transformation

Raises ValueError if no ‘scale’ found or doesn’t match ndim.

ndim (int) – Number of image dimensions.

alias of TablesFormatV02

Formatter for the table.

Not ideal. Stores should remain hidden “dimension_separator” is specified at array creation time

FsspecStore | LocalStore

Validates that a list of dicts contains a ‘scale’ transformation

Raises ValueError if no ‘scale’ found or doesn’t match ndim.

ndim (int) – Number of image dimensions.

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
SpatialData
```

Example 2 (unknown):
```unknown
CurrentRasterFormat
```

Example 3 (unknown):
```unknown
RasterFormatV01
```

Example 4 (unknown):
```unknown
RasterFormatV01.init_store()
```

Example 5 (unknown):
```unknown
RasterFormatV01.validate_coordinate_transformations()
```

Example 6 (unknown):
```unknown
CurrentShapesFormat
```

Example 7 (unknown):
```unknown
ShapesFormatV01
```

Example 8 (unknown):
```unknown
ShapesFormatV01.init_store()
```

Example 9 (unknown):
```unknown
ShapesFormatV01.validate_coordinate_transformations()
```

Example 10 (unknown):
```unknown
ShapesFormatV02
```

Example 11 (unknown):
```unknown
ShapesFormatV02.init_store()
```

Example 12 (unknown):
```unknown
ShapesFormatV02.validate_coordinate_transformations()
```

Example 13 (unknown):
```unknown
CurrentPointsFormat
```

Example 14 (unknown):
```unknown
PointsFormatV01
```

Example 15 (unknown):
```unknown
PointsFormatV01.init_store()
```

Example 16 (unknown):
```unknown
PointsFormatV01.validate_coordinate_transformations()
```

Example 17 (unknown):
```unknown
CurrentTablesFormat
```

Example 18 (unknown):
```unknown
TablesFormatV01
```

Example 19 (unknown):
```unknown
TablesFormatV01.init_store()
```

Example 20 (unknown):
```unknown
TablesFormatV01.validate_coordinate_transformations()
```

Example 21 (unknown):
```unknown
ome_zarr.format.Format
```

Example 22 (unknown):
```unknown
spatialdata.SpatialDataFormatType
```

Example 23 (unknown):
```unknown
RasterFormatV03
```

Example 24 (unknown):
```unknown
CoordinateMixinV01
```

Example 25 (unknown):
```unknown
FsspecStore
```

Example 26 (unknown):
```unknown
ShapesFormatV03
```

Example 27 (unknown):
```unknown
FsspecStore
```

Example 28 (unknown):
```unknown
FsspecStore
```

Example 29 (unknown):
```unknown
PointsFormatV02
```

Example 30 (unknown):
```unknown
PointsAttrsMixinV01
```

Example 31 (unknown):
```unknown
FsspecStore
```

Example 32 (unknown):
```unknown
TablesFormatV02
```

Example 33 (unknown):
```unknown
FsspecStore
```

Example 34 (unknown):
```unknown
CurrentRasterFormat
```

Example 35 (unknown):
```unknown
RasterFormatV01
```

Example 36 (unknown):
```unknown
RasterFormatV01.init_store()
```

Example 37 (unknown):
```unknown
RasterFormatV01.validate_coordinate_transformations()
```

Example 38 (unknown):
```unknown
CurrentShapesFormat
```

Example 39 (unknown):
```unknown
ShapesFormatV01
```

Example 40 (unknown):
```unknown
ShapesFormatV01.init_store()
```

Example 41 (unknown):
```unknown
ShapesFormatV01.validate_coordinate_transformations()
```

Example 42 (unknown):
```unknown
ShapesFormatV02
```

Example 43 (unknown):
```unknown
ShapesFormatV02.init_store()
```

Example 44 (unknown):
```unknown
ShapesFormatV02.validate_coordinate_transformations()
```

Example 45 (unknown):
```unknown
CurrentPointsFormat
```

Example 46 (unknown):
```unknown
PointsFormatV01
```

Example 47 (unknown):
```unknown
PointsFormatV01.init_store()
```

Example 48 (unknown):
```unknown
PointsFormatV01.validate_coordinate_transformations()
```

Example 49 (unknown):
```unknown
CurrentTablesFormat
```

Example 50 (unknown):
```unknown
TablesFormatV01
```

Example 51 (unknown):
```unknown
TablesFormatV01.init_store()
```

Example 52 (unknown):
```unknown
TablesFormatV01.validate_coordinate_transformations()
```

---

## I. Use SpatialData with your data: the SpatialData object. — spatialdata

**URL:** http://127.0.0.1:9179/en/stable/tutorials/notebooks/notebooks/examples/models1.html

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
- Reader functions from spatialdata-io#
- Construct a SpatialData object from scratch.#
  - The SpatialData class#
  - Extending existing objects with the incremental IO APIs#
    - Associated Zarr store#
    - Removing elements#
    - Adding elements#
    - Modifying the metadata#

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
SpatialData
```

Example 4 (unknown):
```unknown
SpatialData
```

Example 5 (unknown):
```unknown
spatialdata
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
spatialdata-io
```

Example 9 (unknown):
```unknown
SpatialData
```

Example 10 (unknown):
```unknown
spatialdata
```

Example 11 (unknown):
```unknown
SpatialData
```

Example 12 (unknown):
```unknown
spatialdata
```

Example 13 (unknown):
```unknown
spatialdata
```

Example 14 (unknown):
```unknown
spatialdata
```

Example 15 (unknown):
```unknown
feature_slice.zarr
```

Example 16 (unknown):
```unknown
spatialdata
```

Example 17 (python):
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

Example 18 (python):
```python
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

Example 19 (unknown):
```unknown
spatialdata-io
```

Example 20 (unknown):
```unknown
spatialdata-io
```

Example 21 (python):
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

Example 22 (unknown):
```unknown
visium_hd()
```

Example 23 (unknown):
```unknown
sdata = visium_hd(
    path_read,
    load_all_images=True,
    fullres_image_file="Visium_HD_Mouse_Small_Intestine_tissue_image.btf",
)
```

Example 24 (unknown):
```unknown
spatialdata-io
```

Example 25 (unknown):
```unknown
spatialdata-io
```

Example 26 (unknown):
```unknown
napari-spatialdata
```

Example 27 (unknown):
```unknown
SpatialData
```

Example 28 (unknown):
```unknown
spatialdata-io
```

Example 29 (unknown):
```unknown
SpatialData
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
SpatialData
```

Example 33 (unknown):
```unknown
SpatialData
```

Example 34 (unknown):
```unknown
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

Example 35 (unknown):
```unknown
my_images = {"you": sdata["blobs_image"]}
my_labels = {"can": sdata["blobs_labels"], "use": sdata["blobs_multiscale_labels"]}
my_points = {"any": sdata["blobs_points"], "unique": sdata["blobs_points"]}
my_shapes = {"name": sdata["blobs_circles"]}
my_tables = {"here": sdata["table"]}
```

Example 36 (unknown):
```unknown
SpatialData
```

Example 37 (unknown):
```unknown
# empty object
SpatialData()
```

Example 38 (unknown):
```unknown
SpatialData object
with coordinate systems:
```

Example 39 (unknown):
```unknown
# just points
SpatialData(points=my_points)
```

Example 40 (unknown):
```unknown
SpatialData object
└── Points
      ├── 'any': DataFrame with shape: (<Delayed>, 4) (2D points)
      └── 'unique': DataFrame with shape: (<Delayed>, 4) (2D points)
with coordinate systems:
    ▸ 'global', with elements:
        any (Points), unique (Points)
```

Example 41 (unknown):
```unknown
# full object
SpatialData(images=my_images, labels=my_labels, points=my_points, shapes=my_shapes, tables=my_tables)
```

Example 42 (unknown):
```unknown
SpatialData object
├── Images
│     └── 'you': DataArray[cyx] (3, 512, 512)
├── Labels
│     ├── 'can': DataArray[yx] (512, 512)
│     └── 'use': DataTree[yx] (512, 512), (256, 256), (128, 128)
├── Points
│     ├── 'any': DataFrame with shape: (<Delayed>, 4) (2D points)
│     └── 'unique': DataFrame with shape: (<Delayed>, 4) (2D points)
├── Shapes
│     └── 'name': GeoDataFrame shape: (5, 2) (2D shapes)
└── Tables
      └── 'here': AnnData (26, 3)
with coordinate systems:
    ▸ 'global', with elements:
        you (Images), can (Labels), use (Labels), any (Points), unique (Points), name (Shapes)
```

Example 43 (python):
```python
merged_dict = my_images | my_labels | my_points | my_shapes | my_tables
print(merged_dict.keys())

sdata = SpatialData.from_elements_dict(merged_dict)
print(sdata)
```

Example 44 (unknown):
```unknown
dict_keys(['you', 'can', 'use', 'any', 'unique', 'name', 'here'])
SpatialData object
├── Images
│     └── 'you': DataArray[cyx] (3, 512, 512)
├── Labels
│     ├── 'can': DataArray[yx] (512, 512)
│     └── 'use': DataTree[yx] (512, 512), (256, 256), (128, 128)
├── Points
│     ├── 'any': DataFrame with shape: (<Delayed>, 4) (2D points)
│     └── 'unique': DataFrame with shape: (<Delayed>, 4) (2D points)
├── Shapes
│     └── 'name': GeoDataFrame shape: (5, 2) (2D shapes)
└── Tables
      └── 'here': AnnData (26, 3)
with coordinate systems:
    ▸ 'global', with elements:
        you (Images), can (Labels), use (Labels), any (Points), unique (Points), name (Shapes)
```

Example 45 (python):
```python
# shapes before
print(list(sdata.shapes.keys()))

# let's add a shallow copy
element = sdata["name"]
sdata["another_shape"] = element
print(list(sdata.shapes.keys()))

# let's add a deep copy (we provide APIs for deepcopying elements)
from spatialdata import deepcopy

element2 = deepcopy(sdata["name"])
sdata["yet_another_shape"] = element2
print(list(sdata.shapes.keys()))
```

Example 46 (unknown):
```unknown
['name']
['name', 'another_shape']
['name', 'another_shape', 'yet_another_shape']
```

Example 47 (python):
```python
# if you use unique names here, it will overwrite the previous one (as long as the element is of the same element type)
sdata["name"] = element

import pytest

with pytest.raises(KeyError, match="'Key `name` is not unique, or another case-variant of it exists."):
    sdata.images["name"] = sdata["you"]
```

Example 48 (unknown):
```unknown
del sdata["can"]
```

Example 49 (unknown):
```unknown
assert "can" not in sdata
```

Example 50 (unknown):
```unknown
sdata = sdata.subset(["you", "yet_another_shape"])
sdata
```

Example 51 (unknown):
```unknown
SpatialData object
├── Images
│     └── 'you': DataArray[cyx] (3, 512, 512)
└── Shapes
      └── 'yet_another_shape': GeoDataFrame shape: (5, 2) (2D shapes)
with coordinate systems:
    ▸ 'global', with elements:
        you (Images), yet_another_shape (Shapes)
```

Example 52 (unknown):
```unknown
SpatialData
```

Example 53 (python):
```python
f = Path(tmpdir) / "data.zarr"
sdata.write(f, overwrite=True)
read_again = read_zarr(f)
print(read_again)
```

Example 54 (python):
```python
INFO     The Zarr backing store has been changed from None the new file path: /tmp/tmpprm0huw3/data.zarr           
SpatialData object, with associated Zarr store: /private/tmp/tmpprm0huw3/data.zarr
├── Images
│     └── 'you': DataArray[cyx] (3, 512, 512)
└── Shapes
      └── 'yet_another_shape': GeoDataFrame shape: (5, 2) (2D shapes)
with coordinate systems:
    ▸ 'global', with elements:
        you (Images), yet_another_shape (Shapes)
```

Example 55 (unknown):
```unknown
sdata['name'] = element
```

Example 56 (unknown):
```unknown
SpatialData
```

Example 57 (unknown):
```unknown
SpatialData().path is None
```

Example 58 (unknown):
```unknown
# sdata has been previously written to disk
sdata.path
```

Example 59 (unknown):
```unknown
PosixPath('/tmp/tmpprm0huw3/data.zarr')
```

Example 60 (python):
```python
# read_again has been previously read from disk
read_again.path
```

Example 61 (unknown):
```unknown
PosixPath('/tmp/tmpprm0huw3/data.zarr')
```

Example 62 (unknown):
```unknown
sdata.delete_element_from_disk("yet_another_shape")
```

Example 63 (unknown):
```unknown
sdata["yet_another_shape"]
```

Example 64 (unknown):
```unknown
sdata.elements_paths_on_disk()
```

Example 65 (unknown):
```unknown
['images/you']
```

Example 66 (unknown):
```unknown
del sdata["yet_another_shape"]
```

Example 67 (unknown):
```unknown
new_image = sdata["you"]
sdata["new_image"] = new_image
sdata.write_element("new_image")
```

Example 68 (unknown):
```unknown
sdata.elements_paths_on_disk()
```

Example 69 (unknown):
```unknown
['images/new_image', 'images/you']
```

Example 70 (unknown):
```unknown
SpatialData
```

Example 71 (unknown):
```unknown
write_transformations()
```

Example 72 (python):
```python
write_metadata()
```

Example 73 (python):
```python
write_consolidated_metadata()
```

Example 74 (unknown):
```unknown
spatialdata-io
```

Example 75 (unknown):
```unknown
SpatialData
```

Example 76 (unknown):
```unknown
SpatialData
```

---

## Models — spatialdata

**URL:** http://127.0.0.1:9179/en/stable/api/models.html

**Contents:**
- Models
- Contents
- Models#

The elements (building-blocks) that constitute SpatialData.

Validate (or parse) raster data.

data (ndarray[tuple[Any, ...], dtype[floating[Any]]] | DataArray | Array) – Data to validate (or parse). The shape of the data should be c(z)yx for 2D (3D) images and (z)yx for 2D ( 3D) labels. If you have a 2D image with shape yx, you can use numpy.expand_dims() (or an equivalent function) to add a channel dimension.

dims (Sequence[str] | None (default: None)) – Dimensions of the data (e.g. [‘c’, ‘y’, ‘x’] for 2D image data). If the data is a xarray.DataArray, the dimensions can also be inferred from the data. If the dimensions are not in the order (c)(z)yx, the data will be transposed to match the order.

c_coords (str | list[str] | None) – Channel names of image data. Must be equal to the length of dimension ‘c’. Only supported for Image models.

transformations (dict[str, BaseTransformation] | None (default: None)) – Dictionary of transformations to apply to the data. The key is the name of the target coordinate system, the value is the transformation to apply. By default, a single Identity transformation mapping to the "global" coordinate system is applied.

scale_factors (Sequence[dict[str, int] | int] | None (default: None)) – Scale factors to apply to construct a multiscale image (datatree.DataTree). If None, a xarray.DataArray is returned instead. Importantly, each scale factor is relative to the previous scale factor. For example, if the scale factors are [2, 2, 2], the returned multiscale image will have 4 scales. The original image and then the 2x, 4x and 8x downsampled images.

method (Methods | None (default: None)) – Method to use for multiscale downsampling (default is 'nearest'). Please refer to multiscale_spatial_image.to_multiscale for details.n Note (advanced): the default choice ('nearest') will keep the original scale lazy and compute each downscaled version. On the other hand 'xarray_coarsen' will compute each scale lazily (this implies that each scale will be recomputed each time it is accessed unless .persist() is manually called to cache the intermediate results). Please refer direclty to the source code of to_multiscale() in the multiscale-spatial-image for precise information on how this is handled.

chunks (int | tuple[int, ...] | tuple[tuple[int, ...], ...] | Mapping[Any, None | int | tuple[int, ...]] | None (default: None)) – Chunks to use for dask array.

kwargs (Any) – Additional arguments for to_spatial_image(). In particular the c_coords kwargs argument (an iterable) can be used to set the channel coordinates for image data. c_coords is not available for labels data as labels do not have channels.

: xarray.DataArray or datatree.DataTree

: xarray.DataArray or datatree.DataTree

If you have an image with 3 or 4 channels and you want to interpret it as an RGB or RGB(A) image, you can use the c_coords argument to specify the channel coordinates as ["r", "g", "b"] or ["r", "g", "b", "a"].

You can also pass the rgb argument to kwargs to automatically set the c_coords to ["r", "g", "b"]. Please refer to to_spatial_image() for more information. Note: if you set rgb=None in kwargs, 3-4 channel images will be interpreted automatically as RGB(A) images.

Setting axes / dims In case of the data being a numpy or dask array, there are no named axes yet. In this case, we first try to use the dimensions specified by the user in the dims argument of .parse. These dimensions are used to potentially transpose the data to match the order (c)(z)yx. See the description of the dims argument above. If dims is not specified, the dims are set to (c)(z)yx, dependent on the number of dimensions of the data.

data (Any) – Data to validate.

ValueError – If data is not valid.

Validate (or parse) raster data.

data (ndarray[tuple[Any, ...], dtype[floating[Any]]] | DataArray | Array) – Data to validate (or parse). The shape of the data should be c(z)yx for 2D (3D) images and (z)yx for 2D ( 3D) labels. If you have a 2D image with shape yx, you can use numpy.expand_dims() (or an equivalent function) to add a channel dimension.

dims (Sequence[str] | None (default: None)) – Dimensions of the data (e.g. [‘c’, ‘y’, ‘x’] for 2D image data). If the data is a xarray.DataArray, the dimensions can also be inferred from the data. If the dimensions are not in the order (c)(z)yx, the data will be transposed to match the order.

c_coords (str | list[str] | None) – Channel names of image data. Must be equal to the length of dimension ‘c’. Only supported for Image models.

transformations (dict[str, BaseTransformation] | None (default: None)) – Dictionary of transformations to apply to the data. The key is the name of the target coordinate system, the value is the transformation to apply. By default, a single Identity transformation mapping to the "global" coordinate system is applied.

scale_factors (Sequence[dict[str, int] | int] | None (default: None)) – Scale factors to apply to construct a multiscale image (datatree.DataTree). If None, a xarray.DataArray is returned instead. Importantly, each scale factor is relative to the previous scale factor. For example, if the scale factors are [2, 2, 2], the returned multiscale image will have 4 scales. The original image and then the 2x, 4x and 8x downsampled images.

method (Methods | None (default: None)) – Method to use for multiscale downsampling (default is 'nearest'). Please refer to multiscale_spatial_image.to_multiscale for details.n Note (advanced): the default choice ('nearest') will keep the original scale lazy and compute each downscaled version. On the other hand 'xarray_coarsen' will compute each scale lazily (this implies that each scale will be recomputed each time it is accessed unless .persist() is manually called to cache the intermediate results). Please refer direclty to the source code of to_multiscale() in the multiscale-spatial-image for precise information on how this is handled.

chunks (int | tuple[int, ...] | tuple[tuple[int, ...], ...] | Mapping[Any, None | int | tuple[int, ...]] | None (default: None)) – Chunks to use for dask array.

kwargs (Any) – Additional arguments for to_spatial_image(). In particular the c_coords kwargs argument (an iterable) can be used to set the channel coordinates for image data. c_coords is not available for labels data as labels do not have channels.

: xarray.DataArray or datatree.DataTree

: xarray.DataArray or datatree.DataTree

If you have an image with 3 or 4 channels and you want to interpret it as an RGB or RGB(A) image, you can use the c_coords argument to specify the channel coordinates as ["r", "g", "b"] or ["r", "g", "b", "a"].

You can also pass the rgb argument to kwargs to automatically set the c_coords to ["r", "g", "b"]. Please refer to to_spatial_image() for more information. Note: if you set rgb=None in kwargs, 3-4 channel images will be interpreted automatically as RGB(A) images.

Setting axes / dims In case of the data being a numpy or dask array, there are no named axes yet. In this case, we first try to use the dimensions specified by the user in the dims argument of .parse. These dimensions are used to potentially transpose the data to match the order (c)(z)yx. See the description of the dims argument above. If dims is not specified, the dims are set to (c)(z)yx, dependent on the number of dimensions of the data.

data (Any) – Data to validate.

ValueError – If data is not valid.

Validate (or parse) raster data.

data – Data to validate (or parse). The shape of the data should be c(z)yx for 2D (3D) images and (z)yx for 2D ( 3D) labels. If you have a 2D image with shape yx, you can use numpy.expand_dims() (or an equivalent function) to add a channel dimension.

dims – Dimensions of the data (e.g. [‘c’, ‘y’, ‘x’] for 2D image data). If the data is a xarray.DataArray, the dimensions can also be inferred from the data. If the dimensions are not in the order (c)(z)yx, the data will be transposed to match the order.

c_coords (str | list[str] | None) – Channel names of image data. Must be equal to the length of dimension ‘c’. Only supported for Image models.

transformations – Dictionary of transformations to apply to the data. The key is the name of the target coordinate system, the value is the transformation to apply. By default, a single Identity transformation mapping to the "global" coordinate system is applied.

scale_factors – Scale factors to apply to construct a multiscale image (datatree.DataTree). If None, a xarray.DataArray is returned instead. Importantly, each scale factor is relative to the previous scale factor. For example, if the scale factors are [2, 2, 2], the returned multiscale image will have 4 scales. The original image and then the 2x, 4x and 8x downsampled images.

method – Method to use for multiscale downsampling (default is 'nearest'). Please refer to multiscale_spatial_image.to_multiscale for details.n Note (advanced): the default choice ('nearest') will keep the original scale lazy and compute each downscaled version. On the other hand 'xarray_coarsen' will compute each scale lazily (this implies that each scale will be recomputed each time it is accessed unless .persist() is manually called to cache the intermediate results). Please refer direclty to the source code of to_multiscale() in the multiscale-spatial-image for precise information on how this is handled.

chunks – Chunks to use for dask array.

kwargs (Any) – Additional arguments for to_spatial_image(). In particular the c_coords kwargs argument (an iterable) can be used to set the channel coordinates for image data. c_coords is not available for labels data as labels do not have channels.

: xarray.DataArray or datatree.DataTree

: xarray.DataArray or datatree.DataTree

If you have an image with 3 or 4 channels and you want to interpret it as an RGB or RGB(A) image, you can use the c_coords argument to specify the channel coordinates as ["r", "g", "b"] or ["r", "g", "b", "a"].

You can also pass the rgb argument to kwargs to automatically set the c_coords to ["r", "g", "b"]. Please refer to to_spatial_image() for more information. Note: if you set rgb=None in kwargs, 3-4 channel images will be interpreted automatically as RGB(A) images.

Setting axes / dims In case of the data being a numpy or dask array, there are no named axes yet. In this case, we first try to use the dimensions specified by the user in the dims argument of .parse. These dimensions are used to potentially transpose the data to match the order (c)(z)yx. See the description of the dims argument above. If dims is not specified, the dims are set to (c)(z)yx, dependent on the number of dimensions of the data.

data (Any) – Data to validate.

ValueError – If data is not valid.

Validate (or parse) raster data.

data – Data to validate (or parse). The shape of the data should be c(z)yx for 2D (3D) images and (z)yx for 2D ( 3D) labels. If you have a 2D image with shape yx, you can use numpy.expand_dims() (or an equivalent function) to add a channel dimension.

dims – Dimensions of the data (e.g. [‘c’, ‘y’, ‘x’] for 2D image data). If the data is a xarray.DataArray, the dimensions can also be inferred from the data. If the dimensions are not in the order (c)(z)yx, the data will be transposed to match the order.

c_coords (str | list[str] | None) – Channel names of image data. Must be equal to the length of dimension ‘c’. Only supported for Image models.

transformations – Dictionary of transformations to apply to the data. The key is the name of the target coordinate system, the value is the transformation to apply. By default, a single Identity transformation mapping to the "global" coordinate system is applied.

scale_factors – Scale factors to apply to construct a multiscale image (datatree.DataTree). If None, a xarray.DataArray is returned instead. Importantly, each scale factor is relative to the previous scale factor. For example, if the scale factors are [2, 2, 2], the returned multiscale image will have 4 scales. The original image and then the 2x, 4x and 8x downsampled images.

method – Method to use for multiscale downsampling (default is 'nearest'). Please refer to multiscale_spatial_image.to_multiscale for details.n Note (advanced): the default choice ('nearest') will keep the original scale lazy and compute each downscaled version. On the other hand 'xarray_coarsen' will compute each scale lazily (this implies that each scale will be recomputed each time it is accessed unless .persist() is manually called to cache the intermediate results). Please refer direclty to the source code of to_multiscale() in the multiscale-spatial-image for precise information on how this is handled.

chunks – Chunks to use for dask array.

kwargs (Any) – Additional arguments for to_spatial_image(). In particular the c_coords kwargs argument (an iterable) can be used to set the channel coordinates for image data. c_coords is not available for labels data as labels do not have channels.

: xarray.DataArray or datatree.DataTree

: xarray.DataArray or datatree.DataTree

If you have an image with 3 or 4 channels and you want to interpret it as an RGB or RGB(A) image, you can use the c_coords argument to specify the channel coordinates as ["r", "g", "b"] or ["r", "g", "b", "a"].

You can also pass the rgb argument to kwargs to automatically set the c_coords to ["r", "g", "b"]. Please refer to to_spatial_image() for more information. Note: if you set rgb=None in kwargs, 3-4 channel images will be interpreted automatically as RGB(A) images.

Setting axes / dims In case of the data being a numpy or dask array, there are no named axes yet. In this case, we first try to use the dimensions specified by the user in the dims argument of .parse. These dimensions are used to potentially transpose the data to match the order (c)(z)yx. See the description of the dims argument above. If dims is not specified, the dims are set to (c)(z)yx, dependent on the number of dimensions of the data.

data (Any) – Data to validate.

ValueError – If data is not valid.

data (GeoDataFrame) – geopandas.GeoDataFrame to validate.

Check that the Shapes element is either composed of Point or Polygon/MultiPolygon.

gdf (GeoDataFrame) – The Shapes element.

ValueError – When the geometry column composing the object does not satisfy the type requirements.

This function is not called by ShapesModel.validate() because computing the unique types by default could be expensive.

data (Any) – Data to parse: If numpy.ndarray, it assumes the shapes are parsed as ragged arrays, in case of shapely.Polygon or shapely.MultiPolygon. Therefore additional arguments offsets and geometry must be provided if Path or str, it’s read as a GeoJSON file. If geopandas.GeoDataFrame, it’s validated. The object needs to have a column called geometry which is a geopandas.GeoSeries or shapely objects. Valid options are combinations of shapely.Polygon or shapely.MultiPolygon or shapely.Point. If the geometries are Point, there must be another column called radius.

If numpy.ndarray, it assumes the shapes are parsed as ragged arrays, in case of shapely.Polygon or shapely.MultiPolygon. Therefore additional arguments offsets and geometry must be provided

if Path or str, it’s read as a GeoJSON file.

If geopandas.GeoDataFrame, it’s validated. The object needs to have a column called geometry which is a geopandas.GeoSeries or shapely objects. Valid options are combinations of shapely.Polygon or shapely.MultiPolygon or shapely.Point. If the geometries are Point, there must be another column called radius.

geometry – Geometry type of the shapes. The following geometries are supported: 0: Circles 3: Polygon 6: MultiPolygon

Geometry type of the shapes. The following geometries are supported:

offsets – In the case of shapely.Polygon or shapely.MultiPolygon shapes, in order to initialize the shapes from their ragged array representation, the offsets of the polygons must be provided. Alternatively you can call the parser as ShapesModel.parse(data), where data is a GeoDataFrame object and ignore the offset parameter (recommended).

radius – Size of the Circles. It must be provided if the shapes are Circles.

index – Index of the shapes, must be of type str. If None, it’s generated automatically.

transformations – Transformations of shapes.

kwargs (Any) – Additional arguments for GeoJSON reader.

: geopandas.GeoDataFrame

: geopandas.GeoDataFrame

data (DataFrame) – dask.dataframe.core.DataFrame to validate.

Validate (or parse) points data.

data (Any) – Data to parse: If numpy.ndarray, an annotation pandas.DataFrame can be provided, as well as a feature_key column in the annotation dataframe. Furthermore, numpy.ndarray is assumed to have shape (n_points, axes), with axes being “x”, “y” and optionally “z”. If pandas.DataFrame, a coordinates mapping can be provided with key as valid axes (‘x’, ‘y’, ‘z’) and value as column names in dataframe. If the dataframe already has columns named ‘x’, ‘y’ and ‘z’, the mapping can be omitted.

If numpy.ndarray, an annotation pandas.DataFrame can be provided, as well as a feature_key column in the annotation dataframe. Furthermore, numpy.ndarray is assumed to have shape (n_points, axes), with axes being “x”, “y” and optionally “z”.

If pandas.DataFrame, a coordinates mapping can be provided with key as valid axes (‘x’, ‘y’, ‘z’) and value as column names in dataframe. If the dataframe already has columns named ‘x’, ‘y’ and ‘z’, the mapping can be omitted.

annotation – Annotation dataframe. Only if data is numpy.ndarray. If data is an array, the index of the annotations will be used as the index of the parsed points.

coordinates – Mapping of axes names (keys) to column names (valus) in data. Only if data is pandas.DataFrame. Example: {‘x’: ‘my_x_column’, ‘y’: ‘my_y_column’}. If not provided and data is pandas.DataFrame, and x, y and optionally z are column names, then they will be used as coordinates.

feature_key – Optional, feature key in annotation or data. Example use case: gene id categorical column describing the gene identity of each point.

instance_key – Optional, instance key in annotation or data. Example use case: cell id column, describing which cell a point belongs to. This argument is likely going to be deprecated: scverse/spatialdata#503.

transformations – Transformations of points.

kwargs (Any) – Additional arguments for dask.dataframe.from_array().

: dask.dataframe.core.DataFrame

: dask.dataframe.core.DataFrame

The order of the columns of the dataframe returned by the parser is not guaranteed to be the same as the order of the columns in the dataframe passed as an argument.

Parse the anndata.AnnData to be compatible with the model.

adata (AnnData) – The AnnData object.

region (str | list[str] | None (default: None)) – Region(s) to be used.

region_key (str | None (default: None)) – Key in adata.obs that specifies the region.

instance_key (str | None (default: None)) – Key in adata.obs that specifies the instance.

overwrite_metadata (bool (default: False)) – If True, the region, region_key and instance_key metadata will be overwritten.

data (AnnData) – The data to validate.

: The validated data.

: The validated data.

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
SpatialData
```

Example 2 (unknown):
```unknown
Image2DModel
```

Example 3 (unknown):
```unknown
Image2DModel.parse()
```

Example 4 (unknown):
```unknown
Image2DModel.validate()
```

Example 5 (unknown):
```unknown
Image3DModel
```

Example 6 (unknown):
```unknown
Image3DModel.parse()
```

Example 7 (unknown):
```unknown
Image3DModel.validate()
```

Example 8 (unknown):
```unknown
Labels2DModel
```

Example 9 (unknown):
```unknown
Labels2DModel.parse()
```

Example 10 (unknown):
```unknown
Labels2DModel.validate()
```

Example 11 (unknown):
```unknown
Labels3DModel
```

Example 12 (unknown):
```unknown
Labels3DModel.parse()
```

Example 13 (unknown):
```unknown
Labels3DModel.validate()
```

Example 14 (unknown):
```unknown
ShapesModel
```

Example 15 (unknown):
```unknown
ShapesModel.validate()
```

Example 16 (unknown):
```unknown
ShapesModel.validate_shapes_not_mixed_types()
```

Example 17 (unknown):
```unknown
ShapesModel.parse()
```

Example 18 (unknown):
```unknown
PointsModel
```

Example 19 (unknown):
```unknown
PointsModel.validate()
```

Example 20 (unknown):
```unknown
PointsModel.parse()
```

Example 21 (unknown):
```unknown
TableModel.parse()
```

Example 22 (unknown):
```unknown
TableModel.validate()
```

Example 23 (unknown):
```unknown
SpatialData
```

Example 24 (unknown):
```unknown
RasterSchema
```

Example 25 (unknown):
```unknown
numpy.expand_dims()
```

Example 26 (unknown):
```unknown
xarray.DataArray
```

Example 27 (unknown):
```unknown
BaseTransformation
```

Example 28 (unknown):
```unknown
datatree.DataTree
```

Example 29 (unknown):
```unknown
xarray.DataArray
```

Example 30 (unknown):
```unknown
multiscale_spatial_image.to_multiscale
```

Example 31 (unknown):
```unknown
'xarray_coarsen'
```

Example 32 (unknown):
```unknown
to_multiscale()
```

Example 33 (unknown):
```unknown
multiscale-spatial-image
```

Example 34 (unknown):
```unknown
to_spatial_image()
```

Example 35 (unknown):
```unknown
xarray.DataArray
```

Example 36 (unknown):
```unknown
datatree.DataTree
```

Example 37 (unknown):
```unknown
["r", "g", "b"]
```

Example 38 (unknown):
```unknown
["r", "g", "b", "a"]
```

Example 39 (unknown):
```unknown
["r", "g", "b"]
```

Example 40 (unknown):
```unknown
to_spatial_image()
```

Example 41 (unknown):
```unknown
RasterSchema
```

Example 42 (unknown):
```unknown
numpy.expand_dims()
```

Example 43 (unknown):
```unknown
xarray.DataArray
```

Example 44 (unknown):
```unknown
BaseTransformation
```

Example 45 (unknown):
```unknown
datatree.DataTree
```

Example 46 (unknown):
```unknown
xarray.DataArray
```

Example 47 (unknown):
```unknown
multiscale_spatial_image.to_multiscale
```

Example 48 (unknown):
```unknown
'xarray_coarsen'
```

Example 49 (unknown):
```unknown
to_multiscale()
```

Example 50 (unknown):
```unknown
multiscale-spatial-image
```

Example 51 (unknown):
```unknown
to_spatial_image()
```

Example 52 (unknown):
```unknown
xarray.DataArray
```

Example 53 (unknown):
```unknown
datatree.DataTree
```

Example 54 (unknown):
```unknown
["r", "g", "b"]
```

Example 55 (unknown):
```unknown
["r", "g", "b", "a"]
```

Example 56 (unknown):
```unknown
["r", "g", "b"]
```

Example 57 (unknown):
```unknown
to_spatial_image()
```

Example 58 (unknown):
```unknown
RasterSchema
```

Example 59 (unknown):
```unknown
numpy.expand_dims()
```

Example 60 (unknown):
```unknown
xarray.DataArray
```

Example 61 (unknown):
```unknown
datatree.DataTree
```

Example 62 (unknown):
```unknown
xarray.DataArray
```

Example 63 (unknown):
```unknown
multiscale_spatial_image.to_multiscale
```

Example 64 (unknown):
```unknown
'xarray_coarsen'
```

Example 65 (unknown):
```unknown
to_multiscale()
```

Example 66 (unknown):
```unknown
multiscale-spatial-image
```

Example 67 (unknown):
```unknown
to_spatial_image()
```

Example 68 (unknown):
```unknown
xarray.DataArray
```

Example 69 (unknown):
```unknown
datatree.DataTree
```

Example 70 (unknown):
```unknown
["r", "g", "b"]
```

Example 71 (unknown):
```unknown
["r", "g", "b", "a"]
```

Example 72 (unknown):
```unknown
["r", "g", "b"]
```

Example 73 (unknown):
```unknown
to_spatial_image()
```

Example 74 (unknown):
```unknown
RasterSchema
```

Example 75 (unknown):
```unknown
numpy.expand_dims()
```

Example 76 (unknown):
```unknown
xarray.DataArray
```

Example 77 (unknown):
```unknown
datatree.DataTree
```

Example 78 (unknown):
```unknown
xarray.DataArray
```

Example 79 (unknown):
```unknown
multiscale_spatial_image.to_multiscale
```

Example 80 (unknown):
```unknown
'xarray_coarsen'
```

Example 81 (unknown):
```unknown
to_multiscale()
```

Example 82 (unknown):
```unknown
multiscale-spatial-image
```

Example 83 (unknown):
```unknown
to_spatial_image()
```

Example 84 (unknown):
```unknown
xarray.DataArray
```

Example 85 (unknown):
```unknown
datatree.DataTree
```

Example 86 (unknown):
```unknown
["r", "g", "b"]
```

Example 87 (unknown):
```unknown
["r", "g", "b", "a"]
```

Example 88 (unknown):
```unknown
["r", "g", "b"]
```

Example 89 (unknown):
```unknown
to_spatial_image()
```

Example 90 (unknown):
```unknown
GeoDataFrame
```

Example 91 (unknown):
```unknown
geopandas.GeoDataFrame
```

Example 92 (unknown):
```unknown
GeoDataFrame
```

Example 93 (unknown):
```unknown
numpy.ndarray
```

Example 94 (unknown):
```unknown
shapely.Polygon
```

Example 95 (unknown):
```unknown
shapely.MultiPolygon
```

Example 96 (unknown):
```unknown
geopandas.GeoDataFrame
```

Example 97 (unknown):
```unknown
geopandas.GeoSeries
```

Example 98 (unknown):
```unknown
shapely.Polygon
```

Example 99 (unknown):
```unknown
shapely.MultiPolygon
```

Example 100 (unknown):
```unknown
shapely.Point
```

Example 101 (unknown):
```unknown
MultiPolygon
```

Example 102 (unknown):
```unknown
shapely.Polygon
```

Example 103 (unknown):
```unknown
shapely.MultiPolygon
```

Example 104 (unknown):
```unknown
ShapesModel.parse(data)
```

Example 105 (unknown):
```unknown
GeoDataFrame
```

Example 106 (unknown):
```unknown
GeoDataFrame
```

Example 107 (unknown):
```unknown
geopandas.GeoDataFrame
```

Example 108 (unknown):
```unknown
dask.dataframe.core.DataFrame
```

Example 109 (unknown):
```unknown
numpy.ndarray
```

Example 110 (unknown):
```unknown
pandas.DataFrame
```

Example 111 (unknown):
```unknown
feature_key
```

Example 112 (unknown):
```unknown
numpy.ndarray
```

Example 113 (unknown):
```unknown
(n_points, axes)
```

Example 114 (unknown):
```unknown
pandas.DataFrame
```

Example 115 (unknown):
```unknown
coordinates
```

Example 116 (unknown):
```unknown
numpy.ndarray
```

Example 117 (unknown):
```unknown
pandas.DataFrame
```

Example 118 (unknown):
```unknown
pandas.DataFrame
```

Example 119 (unknown):
```unknown
dask.dataframe.from_array()
```

Example 120 (unknown):
```unknown
dask.dataframe.core.DataFrame
```

Example 121 (unknown):
```unknown
anndata.AnnData
```

Example 122 (unknown):
```unknown
instance_key
```

Example 123 (unknown):
```unknown
Image2DModel
```

Example 124 (unknown):
```unknown
Image2DModel.parse()
```

Example 125 (unknown):
```unknown
Image2DModel.validate()
```

Example 126 (unknown):
```unknown
Image3DModel
```

Example 127 (unknown):
```unknown
Image3DModel.parse()
```

Example 128 (unknown):
```unknown
Image3DModel.validate()
```

Example 129 (unknown):
```unknown
Labels2DModel
```

Example 130 (unknown):
```unknown
Labels2DModel.parse()
```

Example 131 (unknown):
```unknown
Labels2DModel.validate()
```

Example 132 (unknown):
```unknown
Labels3DModel
```

Example 133 (unknown):
```unknown
Labels3DModel.parse()
```

Example 134 (unknown):
```unknown
Labels3DModel.validate()
```

Example 135 (unknown):
```unknown
ShapesModel
```

Example 136 (unknown):
```unknown
ShapesModel.validate()
```

Example 137 (unknown):
```unknown
ShapesModel.validate_shapes_not_mixed_types()
```

Example 138 (unknown):
```unknown
ShapesModel.parse()
```

Example 139 (unknown):
```unknown
PointsModel
```

Example 140 (unknown):
```unknown
PointsModel.validate()
```

Example 141 (unknown):
```unknown
PointsModel.parse()
```

Example 142 (unknown):
```unknown
TableModel.parse()
```

Example 143 (unknown):
```unknown
TableModel.validate()
```

---

## API — spatialdata

**URL:** http://127.0.0.1:9179/en_latest_api.html

**Contents:**
- API
- API#

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
SpatialData
```

---

## Tutorials — spatialdata

**URL:** http://127.0.0.1:9179/en/stable/tutorials/notebooks/notebooks.html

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

---

## Technology focus: Visium HD — spatialdata

**URL:** http://127.0.0.1:9179/en_latest_tutorials_notebooks_notebooks_examples_technology_visium_hd.html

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
  - Plotting the vector geometries#
  - Performant on-the-fly data rasterization#
  - Plotting subsets of the data#
- Plotting clusters#
- Interactive visualization with napari#
  - Vector-based visualization#
  - Raster-based visualization#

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
spatialdata
```

Example 5 (unknown):
```unknown
rasterize_bins()
```

Example 6 (unknown):
```unknown
rasterize_bins()
```

Example 7 (unknown):
```unknown
%load_ext jupyter_black
%load_ext autoreload
%autoreload 2
```

Example 8 (unknown):
```unknown
spatialdata-io
```

Example 9 (unknown):
```unknown
visium_hd.zarr
```

Example 10 (unknown):
```unknown
visium_hd_zarr_path = "./visium_hd.zarr"
```

Example 11 (python):
```python
%%time
import spatialdata as sd
import spatialdata_plot  # noqa: F401

sdata = sd.read_zarr(visium_hd_zarr_path)
sdata
```

Example 12 (python):
```python
# let's make the var names unique; this improves performance in accessing the tabular data and is necessary to be able to plot the data
for table in sdata.tables.values():
    table.var_names_make_unique()
```

Example 13 (python):
```python
import matplotlib.pyplot as plt

axes = plt.subplots(1, 2, figsize=(10, 5))[1].flatten()
sdata.pl.render_images("Visium_HD_Mouse_Small_Intestine_full_image").pl.show(ax=axes[0], title="Full image")
sdata.pl.render_images("Visium_HD_Mouse_Small_Intestine_cytassist_image").pl.show(ax=axes[1], title="CytAssit image")
```

Example 14 (unknown):
```unknown
spatialdata.get_extent()
```

Example 15 (unknown):
```unknown
spatialdata
```

Example 16 (unknown):
```unknown
ax.set_xlim()
```

Example 17 (python):
```python
from spatialdata import get_extent

data_extent = get_extent(
    sdata["Visium_HD_Mouse_Small_Intestine_full_image"], coordinate_system="Visium_HD_Mouse_Small_Intestine"
)
data_extent
```

Example 18 (python):
```python
from spatialdata import bounding_box_query

queried_cytassist = bounding_box_query(
    sdata["Visium_HD_Mouse_Small_Intestine_cytassist_image"],
    min_coordinate=[data_extent["x"][0], data_extent["y"][0]],
    max_coordinate=[data_extent["x"][1], data_extent["y"][1]],
    axes=("x", "y"),
    target_coordinate_system="Visium_HD_Mouse_Small_Intestine",
)
sdata["queried_cytassist"] = queried_cytassist
```

Example 19 (python):
```python
axes = plt.subplots(1, 2, figsize=(10, 5))[1].flatten()
sdata.pl.render_images("Visium_HD_Mouse_Small_Intestine_full_image").pl.show(ax=axes[0], title="Full image")
sdata.pl.render_images("queried_cytassist").pl.show(ax=axes[1], title="CytAssit image")
```

Example 20 (unknown):
```unknown
SpatialData
```

Example 21 (python):
```python
axes = plt.subplots(1, 2, figsize=(10, 5))[1].flatten()


def crop0(x):
    return bounding_box_query(
        x,
        min_coordinate=[5000, 8000],
        max_coordinate=[10000, 13000],
        axes=("x", "y"),
        target_coordinate_system="Visium_HD_Mouse_Small_Intestine",
    )


crop0(sdata).pl.render_images("Visium_HD_Mouse_Small_Intestine_full_image").pl.show(
    ax=axes[0], title="Full image", coordinate_systems="Visium_HD_Mouse_Small_Intestine"
)
crop0(sdata).pl.render_images("queried_cytassist").pl.show(
    ax=axes[1], title="CytAssit image", coordinate_systems="Visium_HD_Mouse_Small_Intestine"
)
```

Example 22 (unknown):
```unknown
rasterize_bins()
```

Example 23 (python):
```python
%%time
plt.figure(figsize=(10, 10))
ax = plt.gca()

gene_name = "AA986860"
sdata.pl.render_shapes("Visium_HD_Mouse_Small_Intestine_square_016um", color=gene_name, method="datashader").pl.show(
    coordinate_systems="Visium_HD_Mouse_Small_Intestine", ax=ax
)
```

Example 24 (unknown):
```unknown
rasterize_bins()
```

Example 25 (python):
```python
%%time
from spatialdata import rasterize_bins

for bin_size in ["016", "008", "002"]:
    # rasterize_bins() requires a compresed sparse column (csc) matrix
    sdata.tables[f"square_{bin_size}um"].X = sdata.tables[f"square_{bin_size}um"].X.tocsc()
    rasterized = rasterize_bins(
        sdata,
        f"Visium_HD_Mouse_Small_Intestine_square_{bin_size}um",
        f"square_{bin_size}um",
        "array_col",
        "array_row",
    )
    sdata[f"rasterized_{bin_size}um"] = rasterized
```

Example 26 (unknown):
```unknown
%%time
# this is very fast
sdata["rasterized_002um"].sel(c=gene_name).compute()
# this must not be called
# sdata["rasterized_002um"].compute()
```

Example 27 (unknown):
```unknown
scale="full"
```

Example 28 (unknown):
```unknown
spatialdata-plot
```

Example 29 (python):
```python
%%time
plt.figure(figsize=(10, 10))
ax = plt.gca()

sdata.pl.render_images("rasterized_016um", channel=gene_name, scale="full").pl.show(
    coordinate_systems="Visium_HD_Mouse_Small_Intestine", ax=ax
)
```

Example 30 (python):
```python
%%time

from spatialdata_plot.pl.utils import set_zero_in_cmap_to_transparent

for change_limits in [False, True]:
    plt.figure(figsize=(10, 10))
    ax = plt.gca()
    sdata.pl.render_images("rasterized_002um", channel=gene_name, scale="full").pl.show(
        coordinate_systems="Visium_HD_Mouse_Small_Intestine", ax=ax
    )
    sdata["rasterized_002um"]
    if change_limits:
        plt.xlim([14000, 15000])
        plt.ylim([14000, 15000])
plt.show()
```

Example 31 (python):
```python
from matplotlib.colors import ListedColormap

# define the colors for the colormap (black for zeros, white for > 0)
colors = ["#000000", "#ffffff"]  # Black, White
cmap = ListedColormap(colors)

plt.figure(figsize=(10, 10))

# bug: interpolation artifact, everything is black with a few sporadic white points: https://github.com/scverse/spatialdata-plot/issues/351
# ax = plt.gca()
# let's set a small vmax value so that the color is white also after interpolation
# sdata.pl.render_images("rasterized_002um", channel=gene_name, scale="full", vmin=0, vmax=0.01, cmap=cmap).pl.show(
# coordinate_systems="global", ax=ax
# )

# workaround
plt.imshow(sdata["rasterized_002um"].sel(c=gene_name).data.compute(), cmap=cmap, vmin=0, vmax=0.01)
plt.colorbar()

plt.show()
```

Example 32 (unknown):
```unknown
rasterize_bins()
```

Example 33 (unknown):
```unknown
sdata_small = sdata.query.bounding_box(
    min_coordinate=[7000, 11000],
    max_coordinate=[10000, 14000],
    axes=("x", "y"),
    target_coordinate_system="Visium_HD_Mouse_Small_Intestine",
)
```

Example 34 (unknown):
```unknown
gene_name = "AA986860"
sdata_small.pl.render_shapes("Visium_HD_Mouse_Small_Intestine_square_016um", color=gene_name).pl.show(
    coordinate_systems="Visium_HD_Mouse_Small_Intestine"
)
```

Example 35 (unknown):
```unknown
gene_name = "AA986860"
sdata_small.pl.render_shapes(
    "Visium_HD_Mouse_Small_Intestine_square_016um", color=gene_name, method="datashader"
).pl.show(coordinate_systems="Visium_HD_Mouse_Small_Intestine")
```

Example 36 (unknown):
```unknown
gene_name = "AA986860"

for bin_size in [16, 8, 2]:
    sdata_small.pl.render_shapes(
        f"Visium_HD_Mouse_Small_Intestine_square_{bin_size:03}um",
        color=gene_name,
        method="datashader",
    ).pl.show(coordinate_systems="Visium_HD_Mouse_Small_Intestine", title=f"bin_size={bin_size}µm", figsize=(10, 10))
```

Example 37 (unknown):
```unknown
# let's display the areas where no expression is detected as transparent
new_cmap = set_zero_in_cmap_to_transparent(cmap="viridis")
new_cmap
```

Example 38 (unknown):
```unknown
gene_name = "AA986860"

for bin_size in [16, 8]:
    sdata_small.pl.render_images("Visium_HD_Mouse_Small_Intestine_full_image").pl.render_shapes(
        f"Visium_HD_Mouse_Small_Intestine_square_{bin_size:03}um", color=gene_name, cmap=new_cmap
    ).pl.show(coordinate_systems="Visium_HD_Mouse_Small_Intestine", title=f"bin_size={bin_size}µm", figsize=(10, 10))
```

Example 39 (unknown):
```unknown
sdata_small
```

Example 40 (python):
```python
method='matplotlib'
```

Example 41 (python):
```python
def crop1(x):
    return bounding_box_query(
        x,
        min_coordinate=[9000, 11000],
        max_coordinate=[10000, 12000],
        axes=("x", "y"),
        target_coordinate_system="Visium_HD_Mouse_Small_Intestine",
    )


crop1(sdata_small).pl.render_images("Visium_HD_Mouse_Small_Intestine_full_image").pl.render_shapes(
    "Visium_HD_Mouse_Small_Intestine_square_002um", color=gene_name, cmap=new_cmap, method="matplotlib"
).pl.show(coordinate_systems="Visium_HD_Mouse_Small_Intestine", title="bin_size=2µm", figsize=(10, 10))
```

Example 42 (unknown):
```unknown
gene_expression_graphclust
```

Example 43 (python):
```python
import os
from tempfile import TemporaryDirectory

import pandas as pd
import requests

# For convenience we rehost the single file containing the clusters we are interested in.
# Let's download it in a temporary directory and read it in a pandas DataFrame. The file is 2 MB.
clusters_file_url = "https://s3.embl.de/spatialdata/misc/visium_hd_mouse_intestine_16um_graphclust.csv"

with TemporaryDirectory() as tmpdir:
    path = os.path.join(tmpdir, "data.csv")
    response = requests.get(clusters_file_url)
    with open(path, "wb") as f:
        f.write(response.content)
    df = pd.read_csv(path)
```

Example 44 (python):
```python
# let's convert the Cluster dtype from int64 to categorical since later we want the plots to use a categorical colormap
df["Cluster"] = df["Cluster"].astype("category")
df.set_index("Barcode", inplace=True)
```

Example 45 (unknown):
```unknown
sdata["square_016um"].obs.head(3)
```

Example 46 (unknown):
```unknown
sdata["square_016um"].obs["Cluster"] = df["Cluster"]
```

Example 47 (unknown):
```unknown
%%time
crop0(sdata).pl.render_images("Visium_HD_Mouse_Small_Intestine_full_image").pl.render_shapes(
    "Visium_HD_Mouse_Small_Intestine_square_016um", color="Cluster"
).pl.show(coordinate_systems="Visium_HD_Mouse_Small_Intestine", title="bin_size=016µm", figsize=(10, 10))
```

Example 48 (unknown):
```unknown
napari-spatialdata
```

Example 49 (unknown):
```unknown
to_circles()
```

Example 50 (unknown):
```unknown
get_centroids()
```

Example 51 (unknown):
```unknown
rasterized_002um
```

Example 52 (unknown):
```unknown
rasterized_008um
```

Example 53 (unknown):
```unknown
rasterized_002um
```

Example 54 (unknown):
```unknown
rasterize_bins()
```

Example 55 (unknown):
```unknown
rasterize_bins()
```

Example 56 (unknown):
```unknown
napari-spatialdata
```

Example 57 (python):
```python
# the 'rasterize_002um' image, and the `new_cmap` variable have been created ealier in the notebook
# below we open napari in headless-mode and preload a layer, then we programmatically set a custom colormap

from napari.utils.colormaps import Colormap
from napari_spatialdata import Interactive

napari_cmap = Colormap(new_cmap.colors, "viridis_zero_transparent")

interactive = Interactive(sdata, headless=True)
interactive.add_element(f"rasterized_002um", "global", view_element_system=True)
interactive.get_layer(f"rasterized_002um").colormap = napari_cmap
interactive.run()
```

---

## Models — spatialdata

**URL:** http://127.0.0.1:9179/en_latest_api_models.html

**Contents:**
- Models
- Contents
- Models#

The elements (building-blocks) that constitute SpatialData.

Validate (or parse) raster data.

data (ndarray[tuple[Any, ...], dtype[floating[Any]]] | DataArray | Array) – Data to validate (or parse). The shape of the data should be c(z)yx for 2D (3D) images and (z)yx for 2D ( 3D) labels. If you have a 2D image with shape yx, you can use numpy.expand_dims() (or an equivalent function) to add a channel dimension.

dims (Sequence[str] | None (default: None)) – Dimensions of the data (e.g. [‘c’, ‘y’, ‘x’] for 2D image data). If the data is a xarray.DataArray, the dimensions can also be inferred from the data. If the dimensions are not in the order (c)(z)yx, the data will be transposed to match the order.

c_coords (str | list[str] | None) – Channel names of image data. Must be equal to the length of dimension ‘c’. Only supported for Image models.

transformations (dict[str, BaseTransformation] | None (default: None)) – Dictionary of transformations to apply to the data. The key is the name of the target coordinate system, the value is the transformation to apply. By default, a single Identity transformation mapping to the "global" coordinate system is applied.

scale_factors (Sequence[dict[str, int] | int] | None (default: None)) – Scale factors to apply to construct a multiscale image (datatree.DataTree). If None, a xarray.DataArray is returned instead. Importantly, each scale factor is relative to the previous scale factor. For example, if the scale factors are [2, 2, 2], the returned multiscale image will have 4 scales. The original image and then the 2x, 4x and 8x downsampled images.

method (Methods | None (default: None)) – Method to use for multiscale downsampling (default is 'nearest'). Please refer to multiscale_spatial_image.to_multiscale for details.n Note (advanced): the default choice ('nearest') will keep the original scale lazy and compute each downscaled version. On the other hand 'xarray_coarsen' will compute each scale lazily (this implies that each scale will be recomputed each time it is accessed unless .persist() is manually called to cache the intermediate results). Please refer direclty to the source code of to_multiscale() in the multiscale-spatial-image for precise information on how this is handled.

chunks (int | tuple[int, ...] | tuple[tuple[int, ...], ...] | Mapping[Any, None | int | tuple[int, ...]] | None (default: None)) – Chunks to use for dask array.

kwargs (Any) – Additional arguments for to_spatial_image(). In particular the c_coords kwargs argument (an iterable) can be used to set the channel coordinates for image data. c_coords is not available for labels data as labels do not have channels.

: xarray.DataArray or datatree.DataTree

: xarray.DataArray or datatree.DataTree

If you have an image with 3 or 4 channels and you want to interpret it as an RGB or RGB(A) image, you can use the c_coords argument to specify the channel coordinates as ["r", "g", "b"] or ["r", "g", "b", "a"].

You can also pass the rgb argument to kwargs to automatically set the c_coords to ["r", "g", "b"]. Please refer to to_spatial_image() for more information. Note: if you set rgb=None in kwargs, 3-4 channel images will be interpreted automatically as RGB(A) images.

Setting axes / dims In case of the data being a numpy or dask array, there are no named axes yet. In this case, we first try to use the dimensions specified by the user in the dims argument of .parse. These dimensions are used to potentially transpose the data to match the order (c)(z)yx. See the description of the dims argument above. If dims is not specified, the dims are set to (c)(z)yx, dependent on the number of dimensions of the data.

data (Any) – Data to validate.

ValueError – If data is not valid.

Validate (or parse) raster data.

data (ndarray[tuple[Any, ...], dtype[floating[Any]]] | DataArray | Array) – Data to validate (or parse). The shape of the data should be c(z)yx for 2D (3D) images and (z)yx for 2D ( 3D) labels. If you have a 2D image with shape yx, you can use numpy.expand_dims() (or an equivalent function) to add a channel dimension.

dims (Sequence[str] | None (default: None)) – Dimensions of the data (e.g. [‘c’, ‘y’, ‘x’] for 2D image data). If the data is a xarray.DataArray, the dimensions can also be inferred from the data. If the dimensions are not in the order (c)(z)yx, the data will be transposed to match the order.

c_coords (str | list[str] | None) – Channel names of image data. Must be equal to the length of dimension ‘c’. Only supported for Image models.

transformations (dict[str, BaseTransformation] | None (default: None)) – Dictionary of transformations to apply to the data. The key is the name of the target coordinate system, the value is the transformation to apply. By default, a single Identity transformation mapping to the "global" coordinate system is applied.

scale_factors (Sequence[dict[str, int] | int] | None (default: None)) – Scale factors to apply to construct a multiscale image (datatree.DataTree). If None, a xarray.DataArray is returned instead. Importantly, each scale factor is relative to the previous scale factor. For example, if the scale factors are [2, 2, 2], the returned multiscale image will have 4 scales. The original image and then the 2x, 4x and 8x downsampled images.

method (Methods | None (default: None)) – Method to use for multiscale downsampling (default is 'nearest'). Please refer to multiscale_spatial_image.to_multiscale for details.n Note (advanced): the default choice ('nearest') will keep the original scale lazy and compute each downscaled version. On the other hand 'xarray_coarsen' will compute each scale lazily (this implies that each scale will be recomputed each time it is accessed unless .persist() is manually called to cache the intermediate results). Please refer direclty to the source code of to_multiscale() in the multiscale-spatial-image for precise information on how this is handled.

chunks (int | tuple[int, ...] | tuple[tuple[int, ...], ...] | Mapping[Any, None | int | tuple[int, ...]] | None (default: None)) – Chunks to use for dask array.

kwargs (Any) – Additional arguments for to_spatial_image(). In particular the c_coords kwargs argument (an iterable) can be used to set the channel coordinates for image data. c_coords is not available for labels data as labels do not have channels.

: xarray.DataArray or datatree.DataTree

: xarray.DataArray or datatree.DataTree

If you have an image with 3 or 4 channels and you want to interpret it as an RGB or RGB(A) image, you can use the c_coords argument to specify the channel coordinates as ["r", "g", "b"] or ["r", "g", "b", "a"].

You can also pass the rgb argument to kwargs to automatically set the c_coords to ["r", "g", "b"]. Please refer to to_spatial_image() for more information. Note: if you set rgb=None in kwargs, 3-4 channel images will be interpreted automatically as RGB(A) images.

Setting axes / dims In case of the data being a numpy or dask array, there are no named axes yet. In this case, we first try to use the dimensions specified by the user in the dims argument of .parse. These dimensions are used to potentially transpose the data to match the order (c)(z)yx. See the description of the dims argument above. If dims is not specified, the dims are set to (c)(z)yx, dependent on the number of dimensions of the data.

data (Any) – Data to validate.

ValueError – If data is not valid.

Validate (or parse) raster data.

data – Data to validate (or parse). The shape of the data should be c(z)yx for 2D (3D) images and (z)yx for 2D ( 3D) labels. If you have a 2D image with shape yx, you can use numpy.expand_dims() (or an equivalent function) to add a channel dimension.

dims – Dimensions of the data (e.g. [‘c’, ‘y’, ‘x’] for 2D image data). If the data is a xarray.DataArray, the dimensions can also be inferred from the data. If the dimensions are not in the order (c)(z)yx, the data will be transposed to match the order.

c_coords (str | list[str] | None) – Channel names of image data. Must be equal to the length of dimension ‘c’. Only supported for Image models.

transformations – Dictionary of transformations to apply to the data. The key is the name of the target coordinate system, the value is the transformation to apply. By default, a single Identity transformation mapping to the "global" coordinate system is applied.

scale_factors – Scale factors to apply to construct a multiscale image (datatree.DataTree). If None, a xarray.DataArray is returned instead. Importantly, each scale factor is relative to the previous scale factor. For example, if the scale factors are [2, 2, 2], the returned multiscale image will have 4 scales. The original image and then the 2x, 4x and 8x downsampled images.

method – Method to use for multiscale downsampling (default is 'nearest'). Please refer to multiscale_spatial_image.to_multiscale for details.n Note (advanced): the default choice ('nearest') will keep the original scale lazy and compute each downscaled version. On the other hand 'xarray_coarsen' will compute each scale lazily (this implies that each scale will be recomputed each time it is accessed unless .persist() is manually called to cache the intermediate results). Please refer direclty to the source code of to_multiscale() in the multiscale-spatial-image for precise information on how this is handled.

chunks – Chunks to use for dask array.

kwargs (Any) – Additional arguments for to_spatial_image(). In particular the c_coords kwargs argument (an iterable) can be used to set the channel coordinates for image data. c_coords is not available for labels data as labels do not have channels.

: xarray.DataArray or datatree.DataTree

: xarray.DataArray or datatree.DataTree

If you have an image with 3 or 4 channels and you want to interpret it as an RGB or RGB(A) image, you can use the c_coords argument to specify the channel coordinates as ["r", "g", "b"] or ["r", "g", "b", "a"].

You can also pass the rgb argument to kwargs to automatically set the c_coords to ["r", "g", "b"]. Please refer to to_spatial_image() for more information. Note: if you set rgb=None in kwargs, 3-4 channel images will be interpreted automatically as RGB(A) images.

Setting axes / dims In case of the data being a numpy or dask array, there are no named axes yet. In this case, we first try to use the dimensions specified by the user in the dims argument of .parse. These dimensions are used to potentially transpose the data to match the order (c)(z)yx. See the description of the dims argument above. If dims is not specified, the dims are set to (c)(z)yx, dependent on the number of dimensions of the data.

data (Any) – Data to validate.

ValueError – If data is not valid.

Validate (or parse) raster data.

data – Data to validate (or parse). The shape of the data should be c(z)yx for 2D (3D) images and (z)yx for 2D ( 3D) labels. If you have a 2D image with shape yx, you can use numpy.expand_dims() (or an equivalent function) to add a channel dimension.

dims – Dimensions of the data (e.g. [‘c’, ‘y’, ‘x’] for 2D image data). If the data is a xarray.DataArray, the dimensions can also be inferred from the data. If the dimensions are not in the order (c)(z)yx, the data will be transposed to match the order.

c_coords (str | list[str] | None) – Channel names of image data. Must be equal to the length of dimension ‘c’. Only supported for Image models.

transformations – Dictionary of transformations to apply to the data. The key is the name of the target coordinate system, the value is the transformation to apply. By default, a single Identity transformation mapping to the "global" coordinate system is applied.

scale_factors – Scale factors to apply to construct a multiscale image (datatree.DataTree). If None, a xarray.DataArray is returned instead. Importantly, each scale factor is relative to the previous scale factor. For example, if the scale factors are [2, 2, 2], the returned multiscale image will have 4 scales. The original image and then the 2x, 4x and 8x downsampled images.

method – Method to use for multiscale downsampling (default is 'nearest'). Please refer to multiscale_spatial_image.to_multiscale for details.n Note (advanced): the default choice ('nearest') will keep the original scale lazy and compute each downscaled version. On the other hand 'xarray_coarsen' will compute each scale lazily (this implies that each scale will be recomputed each time it is accessed unless .persist() is manually called to cache the intermediate results). Please refer direclty to the source code of to_multiscale() in the multiscale-spatial-image for precise information on how this is handled.

chunks – Chunks to use for dask array.

kwargs (Any) – Additional arguments for to_spatial_image(). In particular the c_coords kwargs argument (an iterable) can be used to set the channel coordinates for image data. c_coords is not available for labels data as labels do not have channels.

: xarray.DataArray or datatree.DataTree

: xarray.DataArray or datatree.DataTree

If you have an image with 3 or 4 channels and you want to interpret it as an RGB or RGB(A) image, you can use the c_coords argument to specify the channel coordinates as ["r", "g", "b"] or ["r", "g", "b", "a"].

You can also pass the rgb argument to kwargs to automatically set the c_coords to ["r", "g", "b"]. Please refer to to_spatial_image() for more information. Note: if you set rgb=None in kwargs, 3-4 channel images will be interpreted automatically as RGB(A) images.

Setting axes / dims In case of the data being a numpy or dask array, there are no named axes yet. In this case, we first try to use the dimensions specified by the user in the dims argument of .parse. These dimensions are used to potentially transpose the data to match the order (c)(z)yx. See the description of the dims argument above. If dims is not specified, the dims are set to (c)(z)yx, dependent on the number of dimensions of the data.

data (Any) – Data to validate.

ValueError – If data is not valid.

data (GeoDataFrame) – geopandas.GeoDataFrame to validate.

Check that the Shapes element is either composed of Point or Polygon/MultiPolygon.

gdf (GeoDataFrame) – The Shapes element.

ValueError – When the geometry column composing the object does not satisfy the type requirements.

This function is not called by ShapesModel.validate() because computing the unique types by default could be expensive.

data (Any) – Data to parse: If numpy.ndarray, it assumes the shapes are parsed as ragged arrays, in case of shapely.Polygon or shapely.MultiPolygon. Therefore additional arguments offsets and geometry must be provided if Path or str, it’s read as a GeoJSON file. If geopandas.GeoDataFrame, it’s validated. The object needs to have a column called geometry which is a geopandas.GeoSeries or shapely objects. Valid options are combinations of shapely.Polygon or shapely.MultiPolygon or shapely.Point. If the geometries are Point, there must be another column called radius.

If numpy.ndarray, it assumes the shapes are parsed as ragged arrays, in case of shapely.Polygon or shapely.MultiPolygon. Therefore additional arguments offsets and geometry must be provided

if Path or str, it’s read as a GeoJSON file.

If geopandas.GeoDataFrame, it’s validated. The object needs to have a column called geometry which is a geopandas.GeoSeries or shapely objects. Valid options are combinations of shapely.Polygon or shapely.MultiPolygon or shapely.Point. If the geometries are Point, there must be another column called radius.

geometry – Geometry type of the shapes. The following geometries are supported: 0: Circles 3: Polygon 6: MultiPolygon

Geometry type of the shapes. The following geometries are supported:

offsets – In the case of shapely.Polygon or shapely.MultiPolygon shapes, in order to initialize the shapes from their ragged array representation, the offsets of the polygons must be provided. Alternatively you can call the parser as ShapesModel.parse(data), where data is a GeoDataFrame object and ignore the offset parameter (recommended).

radius – Size of the Circles. It must be provided if the shapes are Circles.

index – Index of the shapes, must be of type str. If None, it’s generated automatically.

transformations – Transformations of shapes.

kwargs (Any) – Additional arguments for GeoJSON reader.

: geopandas.GeoDataFrame

: geopandas.GeoDataFrame

data (DataFrame) – dask.dataframe.core.DataFrame to validate.

Validate (or parse) points data.

data (Any) – Data to parse: If numpy.ndarray, an annotation pandas.DataFrame can be provided, as well as a feature_key column in the annotation dataframe. Furthermore, numpy.ndarray is assumed to have shape (n_points, axes), with axes being “x”, “y” and optionally “z”. If pandas.DataFrame, a coordinates mapping can be provided with key as valid axes (‘x’, ‘y’, ‘z’) and value as column names in dataframe. If the dataframe already has columns named ‘x’, ‘y’ and ‘z’, the mapping can be omitted.

If numpy.ndarray, an annotation pandas.DataFrame can be provided, as well as a feature_key column in the annotation dataframe. Furthermore, numpy.ndarray is assumed to have shape (n_points, axes), with axes being “x”, “y” and optionally “z”.

If pandas.DataFrame, a coordinates mapping can be provided with key as valid axes (‘x’, ‘y’, ‘z’) and value as column names in dataframe. If the dataframe already has columns named ‘x’, ‘y’ and ‘z’, the mapping can be omitted.

annotation – Annotation dataframe. Only if data is numpy.ndarray. If data is an array, the index of the annotations will be used as the index of the parsed points.

coordinates – Mapping of axes names (keys) to column names (valus) in data. Only if data is pandas.DataFrame. Example: {‘x’: ‘my_x_column’, ‘y’: ‘my_y_column’}. If not provided and data is pandas.DataFrame, and x, y and optionally z are column names, then they will be used as coordinates.

feature_key – Optional, feature key in annotation or data. Example use case: gene id categorical column describing the gene identity of each point.

instance_key – Optional, instance key in annotation or data. Example use case: cell id column, describing which cell a point belongs to. This argument is likely going to be deprecated: scverse/spatialdata#503.

transformations – Transformations of points.

kwargs (Any) – Additional arguments for dask.dataframe.from_array().

: dask.dataframe.core.DataFrame

: dask.dataframe.core.DataFrame

The order of the columns of the dataframe returned by the parser is not guaranteed to be the same as the order of the columns in the dataframe passed as an argument.

Parse the anndata.AnnData to be compatible with the model.

adata (AnnData) – The AnnData object.

region (str | list[str] | None (default: None)) – Region(s) to be used.

region_key (str | None (default: None)) – Key in adata.obs that specifies the region.

instance_key (str | None (default: None)) – Key in adata.obs that specifies the instance.

overwrite_metadata (bool (default: False)) – If True, the region, region_key and instance_key metadata will be overwritten.

data (AnnData) – The data to validate.

: The validated data.

: The validated data.

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
SpatialData
```

Example 2 (unknown):
```unknown
Image2DModel
```

Example 3 (unknown):
```unknown
Image2DModel.parse()
```

Example 4 (unknown):
```unknown
Image2DModel.validate()
```

Example 5 (unknown):
```unknown
Image3DModel
```

Example 6 (unknown):
```unknown
Image3DModel.parse()
```

Example 7 (unknown):
```unknown
Image3DModel.validate()
```

Example 8 (unknown):
```unknown
Labels2DModel
```

Example 9 (unknown):
```unknown
Labels2DModel.parse()
```

Example 10 (unknown):
```unknown
Labels2DModel.validate()
```

Example 11 (unknown):
```unknown
Labels3DModel
```

Example 12 (unknown):
```unknown
Labels3DModel.parse()
```

Example 13 (unknown):
```unknown
Labels3DModel.validate()
```

Example 14 (unknown):
```unknown
ShapesModel
```

Example 15 (unknown):
```unknown
ShapesModel.validate()
```

Example 16 (unknown):
```unknown
ShapesModel.validate_shapes_not_mixed_types()
```

Example 17 (unknown):
```unknown
ShapesModel.parse()
```

Example 18 (unknown):
```unknown
PointsModel
```

Example 19 (unknown):
```unknown
PointsModel.validate()
```

Example 20 (unknown):
```unknown
PointsModel.parse()
```

Example 21 (unknown):
```unknown
TableModel.parse()
```

Example 22 (unknown):
```unknown
TableModel.validate()
```

Example 23 (unknown):
```unknown
SpatialData
```

Example 24 (unknown):
```unknown
RasterSchema
```

Example 25 (unknown):
```unknown
numpy.expand_dims()
```

Example 26 (unknown):
```unknown
xarray.DataArray
```

Example 27 (unknown):
```unknown
BaseTransformation
```

Example 28 (unknown):
```unknown
datatree.DataTree
```

Example 29 (unknown):
```unknown
xarray.DataArray
```

Example 30 (unknown):
```unknown
multiscale_spatial_image.to_multiscale
```

Example 31 (unknown):
```unknown
'xarray_coarsen'
```

Example 32 (unknown):
```unknown
to_multiscale()
```

Example 33 (unknown):
```unknown
multiscale-spatial-image
```

Example 34 (unknown):
```unknown
to_spatial_image()
```

Example 35 (unknown):
```unknown
xarray.DataArray
```

Example 36 (unknown):
```unknown
datatree.DataTree
```

Example 37 (unknown):
```unknown
["r", "g", "b"]
```

Example 38 (unknown):
```unknown
["r", "g", "b", "a"]
```

Example 39 (unknown):
```unknown
["r", "g", "b"]
```

Example 40 (unknown):
```unknown
to_spatial_image()
```

Example 41 (unknown):
```unknown
RasterSchema
```

Example 42 (unknown):
```unknown
numpy.expand_dims()
```

Example 43 (unknown):
```unknown
xarray.DataArray
```

Example 44 (unknown):
```unknown
BaseTransformation
```

Example 45 (unknown):
```unknown
datatree.DataTree
```

Example 46 (unknown):
```unknown
xarray.DataArray
```

Example 47 (unknown):
```unknown
multiscale_spatial_image.to_multiscale
```

Example 48 (unknown):
```unknown
'xarray_coarsen'
```

Example 49 (unknown):
```unknown
to_multiscale()
```

Example 50 (unknown):
```unknown
multiscale-spatial-image
```

Example 51 (unknown):
```unknown
to_spatial_image()
```

Example 52 (unknown):
```unknown
xarray.DataArray
```

Example 53 (unknown):
```unknown
datatree.DataTree
```

Example 54 (unknown):
```unknown
["r", "g", "b"]
```

Example 55 (unknown):
```unknown
["r", "g", "b", "a"]
```

Example 56 (unknown):
```unknown
["r", "g", "b"]
```

Example 57 (unknown):
```unknown
to_spatial_image()
```

Example 58 (unknown):
```unknown
RasterSchema
```

Example 59 (unknown):
```unknown
numpy.expand_dims()
```

Example 60 (unknown):
```unknown
xarray.DataArray
```

Example 61 (unknown):
```unknown
datatree.DataTree
```

Example 62 (unknown):
```unknown
xarray.DataArray
```

Example 63 (unknown):
```unknown
multiscale_spatial_image.to_multiscale
```

Example 64 (unknown):
```unknown
'xarray_coarsen'
```

Example 65 (unknown):
```unknown
to_multiscale()
```

Example 66 (unknown):
```unknown
multiscale-spatial-image
```

Example 67 (unknown):
```unknown
to_spatial_image()
```

Example 68 (unknown):
```unknown
xarray.DataArray
```

Example 69 (unknown):
```unknown
datatree.DataTree
```

Example 70 (unknown):
```unknown
["r", "g", "b"]
```

Example 71 (unknown):
```unknown
["r", "g", "b", "a"]
```

Example 72 (unknown):
```unknown
["r", "g", "b"]
```

Example 73 (unknown):
```unknown
to_spatial_image()
```

Example 74 (unknown):
```unknown
RasterSchema
```

Example 75 (unknown):
```unknown
numpy.expand_dims()
```

Example 76 (unknown):
```unknown
xarray.DataArray
```

Example 77 (unknown):
```unknown
datatree.DataTree
```

Example 78 (unknown):
```unknown
xarray.DataArray
```

Example 79 (unknown):
```unknown
multiscale_spatial_image.to_multiscale
```

Example 80 (unknown):
```unknown
'xarray_coarsen'
```

Example 81 (unknown):
```unknown
to_multiscale()
```

Example 82 (unknown):
```unknown
multiscale-spatial-image
```

Example 83 (unknown):
```unknown
to_spatial_image()
```

Example 84 (unknown):
```unknown
xarray.DataArray
```

Example 85 (unknown):
```unknown
datatree.DataTree
```

Example 86 (unknown):
```unknown
["r", "g", "b"]
```

Example 87 (unknown):
```unknown
["r", "g", "b", "a"]
```

Example 88 (unknown):
```unknown
["r", "g", "b"]
```

Example 89 (unknown):
```unknown
to_spatial_image()
```

Example 90 (unknown):
```unknown
GeoDataFrame
```

Example 91 (unknown):
```unknown
geopandas.GeoDataFrame
```

Example 92 (unknown):
```unknown
GeoDataFrame
```

Example 93 (unknown):
```unknown
numpy.ndarray
```

Example 94 (unknown):
```unknown
shapely.Polygon
```

Example 95 (unknown):
```unknown
shapely.MultiPolygon
```

Example 96 (unknown):
```unknown
geopandas.GeoDataFrame
```

Example 97 (unknown):
```unknown
geopandas.GeoSeries
```

Example 98 (unknown):
```unknown
shapely.Polygon
```

Example 99 (unknown):
```unknown
shapely.MultiPolygon
```

Example 100 (unknown):
```unknown
shapely.Point
```

Example 101 (unknown):
```unknown
MultiPolygon
```

Example 102 (unknown):
```unknown
shapely.Polygon
```

Example 103 (unknown):
```unknown
shapely.MultiPolygon
```

Example 104 (unknown):
```unknown
ShapesModel.parse(data)
```

Example 105 (unknown):
```unknown
GeoDataFrame
```

Example 106 (unknown):
```unknown
GeoDataFrame
```

Example 107 (unknown):
```unknown
geopandas.GeoDataFrame
```

Example 108 (unknown):
```unknown
dask.dataframe.core.DataFrame
```

Example 109 (unknown):
```unknown
numpy.ndarray
```

Example 110 (unknown):
```unknown
pandas.DataFrame
```

Example 111 (unknown):
```unknown
feature_key
```

Example 112 (unknown):
```unknown
numpy.ndarray
```

Example 113 (unknown):
```unknown
(n_points, axes)
```

Example 114 (unknown):
```unknown
pandas.DataFrame
```

Example 115 (unknown):
```unknown
coordinates
```

Example 116 (unknown):
```unknown
numpy.ndarray
```

Example 117 (unknown):
```unknown
pandas.DataFrame
```

Example 118 (unknown):
```unknown
pandas.DataFrame
```

Example 119 (unknown):
```unknown
dask.dataframe.from_array()
```

Example 120 (unknown):
```unknown
dask.dataframe.core.DataFrame
```

Example 121 (unknown):
```unknown
anndata.AnnData
```

Example 122 (unknown):
```unknown
instance_key
```

Example 123 (unknown):
```unknown
Image2DModel
```

Example 124 (unknown):
```unknown
Image2DModel.parse()
```

Example 125 (unknown):
```unknown
Image2DModel.validate()
```

Example 126 (unknown):
```unknown
Image3DModel
```

Example 127 (unknown):
```unknown
Image3DModel.parse()
```

Example 128 (unknown):
```unknown
Image3DModel.validate()
```

Example 129 (unknown):
```unknown
Labels2DModel
```

Example 130 (unknown):
```unknown
Labels2DModel.parse()
```

Example 131 (unknown):
```unknown
Labels2DModel.validate()
```

Example 132 (unknown):
```unknown
Labels3DModel
```

Example 133 (unknown):
```unknown
Labels3DModel.parse()
```

Example 134 (unknown):
```unknown
Labels3DModel.validate()
```

Example 135 (unknown):
```unknown
ShapesModel
```

Example 136 (unknown):
```unknown
ShapesModel.validate()
```

Example 137 (unknown):
```unknown
ShapesModel.validate_shapes_not_mixed_types()
```

Example 138 (unknown):
```unknown
ShapesModel.parse()
```

Example 139 (unknown):
```unknown
PointsModel
```

Example 140 (unknown):
```unknown
PointsModel.validate()
```

Example 141 (unknown):
```unknown
PointsModel.parse()
```

Example 142 (unknown):
```unknown
TableModel.parse()
```

Example 143 (unknown):
```unknown
TableModel.validate()
```

---

## SpatialData object — spatialdata

**URL:** http://127.0.0.1:9179/en/stable/api/SpatialData.html

**Contents:**
- SpatialData object
- Contents
- SpatialData object#

The SpatialData object.

The SpatialData object is a modular container for arbitrary combinations of SpatialElements and annotation tables. The elements can be accesses separately and are stored as standard types (anndata.AnnData, geopandas.GeoDataFrame, xarray.DataArray).

The elements need to pass a validation step. To construct valid elements you can use the parsers that we provide:

images (dict[str, DataArray | DataTree] | None (default: None)) – Dict of 2D and 3D image elements. The following parsers are available: Image2DModel, Image3DModel.

labels (dict[str, DataArray | DataTree] | None (default: None)) – Dict of 2D and 3D labels elements. Labels are regions, they can’t contain annotation, but they can be annotated by a table. The following parsers are available: Labels2DModel, Labels3DModel.

points (dict[str, DataFrame] | None (default: None)) – Dict of points elements. Points can contain annotations. The following parsers is available: PointsModel.

shapes (dict[str, GeoDataFrame] | None (default: None)) – Dict of 2D shapes elements (circles, polygons, multipolygons). Shapes are regions, they can’t contain annotation, but they can be annotated by a table. The following parsers are available: ShapesModel.

table – AnnData table containing annotations for regions (labels and shapes). The following parsers is available: TableModel.

The SpatialElements are stored with standard types:

images and labels are stored as xarray.DataArray or datatree.DataTree objects.

points are stored as dask.dataframe.DataFrame objects.

shapes are stored as geopandas.GeoDataFrame.

The table can annotate regions (shapesor labels) and can be used to store additional information. Points are not regions but 0-dimensional locations. They can’t be annotated by a table, but they can store annotation directly.

Create a SpatialData object from a dict of named elements and an optional table.

elements (dict[str, DataArray | DataTree | GeoDataFrame | DataFrame | AnnData]) – A dict of named elements, e.g. SpatialElements like images and labels and AnnData tables.

attrs (Mapping[Any, Any] | None (default: None)) – Additional attributes to store in the SpatialData object.

: The SpatialData object.

: The SpatialData object.

Get the regions annotated by a table.

table (AnnData) – The AnnData table for which to retrieve annotated regions.

: The annotated regions.

: The annotated regions.

Return the instance key column in table.obs containing for each row the instance id of that row.

table (AnnData) – The AnnData table.

: The instance key column.

: The instance key column.

KeyError – If the instance key column is not found in table.obs.

Get the column of table.obs containing per row the region annotated by that row.

table (AnnData) – The AnnData table.

: The region key column.

: The region key column.

KeyError – If the region key column is not found in table.obs.

Read a SpatialData object from a Zarr storage (on-disk or remote).

file_path (Path | str) – The path or URL to the Zarr storage.

selection (tuple[str] | None (default: None)) – The elements to read (images, labels, points, shapes, table). If None, all elements are read.

reconsolidate_metadata (bool (default: False)) – If the consolidated metadata store got corrupted this can lead to errors when trying to read the data.

: The SpatialData object.

: The SpatialData object.

Update the annotation target of the table using the region_key column in table.obs.

The table must already contain annotation metadata, e.g. the region, region_key and instance_key must already be specified for the table. If this is not the case please use TableModel.parse instead and specify the annotation metadata by passing the correct arguments to that function.

table (AnnData) – The AnnData table for which to set the annotation target.

region_key (str | None (default: None)) – The column in table.obs containing the rows specifying the SpatialElements being annotated. If None the current value for region_key in the annotation metadata of the table is used. If specified but different from the current region_key, the current region_key is overwritten.

: The table for which the annotation target has been set.

: The table for which the annotation target has been set.

Aggregate values by given region.

This function calls spatialdata.aggregate() with the convenience that values and by can be string without having to specify the values_sdata and by_sdata, which in that case will be replaced by self.

Please see spatialdata.aggregate() for the complete docstring.

Delete an element, or list of elements, from the Zarr store associated with the SpatialData object.

The element must be available in-memory and will not be removed from the SpatialData object in-memory storage.

element_name (str | list[str]) – The name(s) of the element(s) to delete.

If you pass a list of names, the elements will be deleted one by one. If an error occurs during the deletion of an element, the deletion of the remaining elements will not be attempted.

Important note on overwriting elements saved on disk. In general, it is not recommended to delete an element from the Zarr store with the intention of saving an updated version of the element that is available only in-memory. This is because data loss may occur if the execution is interrupted during writing.

Here are some recommendations:

the above scenario may be acceptable when the element to save can be easily recreated from the data;

if data recreation is not possible or computationally expensive, it is recommended to first save the element to a different location and then eventually copy it to the original desired location. Please note that this approach is not guaranteed to be always safe (e.g. if multiple processes are trying to write to the same Zarr store simultaneously, then the backup data may become corrupted).

Ultimately, it is the responsibility of the user to consider the implications of the current computational environment (e.g. operating system, local vs network storage, file permissions, …) and call this function appropriately (or implement a tailored solution), to prevent data loss.

Describe if elements are self-contained as a dict of element_name to bool.

: A dictionary of element_name to boolean values indicating whether the elements are self-contained.

: A dictionary of element_name to boolean values indicating whether the elements are self-contained.

Please see spatialdata.SpatialData.is_self_contained() for more information on the semantic of self-contained elements.

Get the paths of the elements in the SpatialData object.

: A list of paths of the elements in the SpatialData object.

: A list of paths of the elements in the SpatialData object.

The paths are relative to the root of the SpatialData object and are in the format “element_type/element_name”.

Get the paths of the elements saved in the Zarr store.

: A list of paths of the elements saved in the Zarr store.

: A list of paths of the elements saved in the Zarr store.

Filter the SpatialData by one (or a list of) coordinate system.

This returns a SpatialData object with the elements containing a transformation mapping to the specified coordinate system(s).

coordinate_system (str | list[str]) – The coordinate system(s) to filter by.

filter_tables (bool (default: True)) – If True (default), the tables will be filtered to only contain regions of an element belonging to the specified coordinate system(s).

include_orphan_tables (bool (default: False)) – If True (not default), include tables that do not annotate SpatialElement(s). Only has an effect if filter_tables is also set to True.

: The filtered SpatialData.

: The filtered SpatialData.

Generate elements within the SpatialData object.

This method generates elements in the SpatialData object (images, labels, points, shapes and tables)

Generator[tuple[str, str, DataArray | DataTree | GeoDataFrame | DataFrame | AnnData], None, None]

: A generator that yields tuples containing the name, description, and element objects themselves.

: A generator that yields tuples containing the name, description, and element objects themselves.

Generate spatial elements within the SpatialData object.

This method generates spatial elements (images, labels, points and shapes).

Generator[tuple[str, str, DataArray | DataTree | GeoDataFrame | DataFrame], None, None]

: A generator that yields tuples containing the element_type (string), name, and SpatialElement objects themselves.

: A generator that yields tuples containing the element_type (string), name, and SpatialElement objects themselves.

Get element from SpatialData object based on corresponding name.

key (str) – The key to lookup in the spatial elements.

default_value (DataArray | DataTree | GeoDataFrame | DataFrame | AnnData | None (default: None)) – The default value (a SpatialElement or a table) to return if the key is not found. Default is None.

DataArray | DataTree | GeoDataFrame | DataFrame | AnnData | None

: The SpatialData element associated with the given key, if found. Otherwise, the default value is returned.

: The SpatialData element associated with the given key, if found. Otherwise, the default value is returned.

Retrieve a specific key from sdata.attrs and return it in the specified format.

key (str) – The key to retrieve from the attrs.

return_as (Optional[Literal['dict', 'json', 'df']] (default: None)) – The format in which to return the data. Options are ‘dict’, ‘json’, ‘df’. If None, the function returns the data in its original format.

sep (str (default: '_')) – Separator for nested keys in flattened data. Defaults to “_”.

flatten (bool (default: True)) – If True, flatten the data if it is a mapping. Defaults to True.

dict[str, Any] | str | DataFrame

: The data associated with the specified key, returned in the specified format. The format can be a dictionary, JSON string, or Pandas DataFrame, depending on the value of return_as.

: The data associated with the specified key, returned in the specified format. The format can be a dictionary, JSON string, or Pandas DataFrame, depending on the value of return_as.

Check if the data is backed by a Zarr storage or if it is in-memory.

Check if an object is self-contained; self-contained objects have a simpler disk storage layout.

A SpatialData object is said to be self-contained if all its SpatialElements or AnnData tables are self-contained. A SpatialElement or AnnData table is said to be self-contained when it does not depend on a Dask computational graph (i.e. it is not “lazy”) or when it is Dask-backed and each file that is read in the Dask computational graph is contained within the Zarr store associated with the SpatialElement.

Currently, Points, Labels and Images are always represented lazily, while Shapes and Tables are always in-memory. Therefore, the latter are always self-contained.

Printing a SpatialData object will show if any of its elements are not self-contained.

element_name (str | None (default: None)) – The name of the element to check. If None, the SpatialData object is checked instead.

: A boolean value indicating whether the SpatialData object is self-contained.

: A boolean value indicating whether the SpatialData object is self-contained.

Generally, it is preferred to work with self-contained SpatialData objects; working with non-self-contained SpatialData objects is possible but requires more care when performing IO operations:

Non-self-contained elements depend on files outside the Zarr store associated with the SpatialData object. Therefore, changes on these external files (such as deletion), will be reflected in the SpatialData object.

When calling write_element() and write_element() metadata, the changes will be applied to the Zarr store associated with the SpatialData object, not on the external files.

Locate a SpatialElement within the SpatialData object and returns its Zarr paths relative to the root.

element (DataArray | DataTree | GeoDataFrame | DataFrame) – The queried SpatialElement

: A list of Zarr paths of the element relative to the root (multiple copies of the same element are allowed). The list is empty if the element is not present.

: A list of Zarr paths of the element relative to the root (multiple copies of the same element are allowed). The list is empty if the element is not present.

Rename coordinate systems.

rename_dict (dict[str, str]) – A dictionary mapping old coordinate system names to new coordinate system names.

The method does not allow to rename a coordinate system into an existing one, unless the existing one is also renamed in the same call.

Set the channel names for an image SpatialElement in the SpatialData object.

This method will overwrite the element in memory with the same element, but with new channel names. If ‘write` is ‘True’, this method assumes that the SpatialData object and the element are already stored on disk as it will also overwrite the channel names metadata on disk. If you do not want to overwrite the element on disk, or it is not stored, set write to False (default).

element_name (str) – Name of the image SpatialElement.

channel_names (str | list[str]) – The channel names to be assigned to the c dimension of the image SpatialElement.

write (bool (default: False)) – Whether to overwrite the channel metadata on disk (lightweight operation). This will not rewrite the pixel data itself (heavy operation).

Set the SpatialElement annotation target of a given AnnData table.

table_name (str) – The name of the table to set the annotation target for.

region (str | Series | list[str]) – The name of the target element for the annotation. This can either be a string or a pandas Series object.

region_key (None | str (default: None)) – The region key for the annotation. If not specified, defaults to None which means the currently set region key is reused.

instance_key (None | str (default: None)) – The instance key for the annotation. If not specified, defaults to None which means the currently set instance key is reused.

ValueError – If the annotation SpatialElement target is not present in the SpatialData object.

TypeError – If no current annotation metadata is found and both region_key and instance_key are not specified.

Before calling this function, you may need to replace the values of the region_key column, or add a new region_key column. For example, by calling: sdata[“table”].obs[“region”] = “my_new_instances”.

Subset the SpatialData object.

element_names (list[str]) – The names of the element_names to subset. If the element_name is the name of a table, this table would be completely included in the subset even if filter_table is True.

filter_table – If True (default), the table is filtered to only contain rows that are annotating regions contained within the element_names.

include_orphan_tables (bool (default: False)) – If True (not default), include tables that do not annotate SpatialElement(s). Only has an effect if filter_tables is also set to True.

: The subsetted SpatialData object.

: The subsetted SpatialData object.

Transform an element to a given coordinate system.

element_name (str) – The name of the element to transform.

target_coordinate_system (str) – The target coordinate system.

maintain_positioning (bool (default: False)) – Default False (most common use case). If True, the data will be transformed but a transformation will be added so that the positioning of the data in the target coordinate system will not change. If you want to align datasets to a common coordinate system you should use the default value.

DataArray | DataTree | GeoDataFrame | DataFrame

: The transformed element.

: The transformed element.

Transform the SpatialData to a given coordinate system.

target_coordinate_system (str) – The target coordinate system.

maintain_positioning (bool (default: False)) – Default False (most common use case). If True, the data will be transformed but a transformation will be added so that the positioning of the data in the target coordinate system will not change. If you want to align datasets to a common coordinate system you should use the default value.

: The transformed SpatialData.

: The transformed SpatialData.

Validate the presence of the annotation target of a SpatialData table in the SpatialData object.

This method validates a table in the SpatialData object to ensure that if annotation metadata is present, the annotation target (SpatialElement) is present in the SpatialData object, the dtypes of the instance key column in the table and the annotation target do not match. Otherwise, a warning is raised.

table (AnnData) – The table potentially annotating a SpatialElement

UserWarning – If the table is annotating elements not present in the SpatialData object.

UserWarning – The dtypes of the instance key column in the table and the annotation target do not match.

Write the SpatialData object to a Zarr store.

file_path (str | Path) – The path to the Zarr store to write to.

overwrite (bool (default: False)) – If True, overwrite the Zarr store if it already exists. If False, write() will fail if the Zarr store already exists.

consolidate_metadata (bool (default: True)) – If True, triggers zarr.convenience.consolidate_metadata(), which writes all the metadata in a single file at the root directory of the store. This makes the data cloud accessible, which is required for certain cloud stores (such as S3).

update_sdata_path (bool (default: True)) – Whether to update the path attribute of the SpatialData object to file_path after a successful write (default yes). Here are the implications. If True, and if the SpatialData object has dask-backed elements, the object will become “notself-contained” because the dask-backed element will have a path that is different from the new sdata.path attribute (now equal to file_path). By re-reading the object from disk, the object will become self-contained again. If False, the SpatialData object will keep its current path attribute, meaning that callingsdata.write_element(), sdata.write_attrs(), … will write the data to the current sdata.path location, not to the file_path location. Please consult spatialdata.SpatialData.is_self_contained() for more information on the implications of working with self-contained and non-self-contained SpatialData objects.

Whether to update the path attribute of the SpatialData object to file_path after a successful write (default yes). Here are the implications.

self-contained” because the dask-backed element will have a path that is different from the new sdata.path attribute (now equal to file_path). By re-reading the object from disk, the object will become self-contained again.

sdata.write_element(), sdata.write_attrs(), … will write the data to the current sdata.path location, not to the file_path location.

Please consult spatialdata.SpatialData.is_self_contained() for more information on the implications of working with self-contained and non-self-contained SpatialData objects.

sdata_formats (RasterFormatV01 | RasterFormatV02 | RasterFormatV03 | ShapesFormatV01 | ShapesFormatV02 | ShapesFormatV03 | PointsFormatV01 | PointsFormatV02 | TablesFormatV01 | TablesFormatV02 | SpatialDataContainerFormatV01 | SpatialDataContainerFormatV02 | list[RasterFormatV01 | RasterFormatV02 | RasterFormatV03 | ShapesFormatV01 | ShapesFormatV02 | ShapesFormatV03 | PointsFormatV01 | PointsFormatV02 | TablesFormatV01 | TablesFormatV02 | SpatialDataContainerFormatV01 | SpatialDataContainerFormatV02] | None (default: None)) – The format to use for writing the elements of the SpatialData object. It is recommended to leave this parameter equal to None (default to latest format for all the elements). If not None, it must be either a format for an element, or a list of formats. For example it can be a subset of the following list [RasterFormatVXX(), ShapesFormatVXX(), PointsFormatVXX(), TablesFormatVXX()]. (XX denote the version number, and should be replaced with the respective format; the version numbers can differ across elements). By default, the latest format is used for all elements, i.e. CurrentRasterFormat, CurrentShapesFormat, CurrentPointsFormat, CurrentTablesFormat. Also, by default, if a format for the SpatialData “container” object (i.e. SpatialDataContainerFormatVXX) is specified, but the format for some elements is unspecified, the element formats will be set to the latest element format compatible with the specified SpatialData container format. All the formats and relationships between them are defined in spatialdata._io.format.py.

Write channel names to disk for a single image element, or for all image elements, without rewriting the data.

element_name (str | None (default: None)) – The name of the element to write the channel names of. If None, write the channel names of all image elements.

Write a single element, or a list of elements, to the Zarr store used for backing.

The element must already be present in the SpatialData object.

element_name (str | list[str]) – The name(s) of the element(s) to write.

overwrite (bool (default: False)) – If True, overwrite the element if it already exists.

sdata_formats (RasterFormatV01 | RasterFormatV02 | RasterFormatV03 | ShapesFormatV01 | ShapesFormatV02 | ShapesFormatV03 | PointsFormatV01 | PointsFormatV02 | TablesFormatV01 | TablesFormatV02 | SpatialDataContainerFormatV01 | SpatialDataContainerFormatV02 | list[RasterFormatV01 | RasterFormatV02 | RasterFormatV03 | ShapesFormatV01 | ShapesFormatV02 | ShapesFormatV03 | PointsFormatV01 | PointsFormatV02 | TablesFormatV01 | TablesFormatV02 | SpatialDataContainerFormatV01 | SpatialDataContainerFormatV02] | None (default: None)) – It is recommended to leave this parameter equal to None. See more details in the documentation ofSpatialData.write().

If you pass a list of names, the elements will be written one by one. If an error occurs during the writing of an element, the writing of the remaining elements will not be attempted.

Write the metadata of a single element, or of all elements, to the Zarr store, without rewriting the data.

Currently only the transformations and the consolidated metadata can be re-written without re-writing the data.

Future versions of SpatialData will support writing the following metadata without requiring a rewrite of the data:

.uns[‘spatialdata_attrs’] metadata for AnnData;

.attrs[‘spatialdata_attrs’] metadata for DaskDataFrame;

OMERO metadata for the channel name of images.

element_name (str | None (default: None)) – The name of the element to write. If None, write the metadata of all elements.

consolidate_metadata (bool | None (default: None)) – If True, consolidate the metadata to more easily support remote reading. By default write the metadata only if the metadata was already consolidated.

write_attrs (bool (default: True)) – If True, write the SpatialData.attrs metadata to the root of the Zarr store.

sdata_format (SpatialDataContainerFormatV01 | SpatialDataContainerFormatV02 | None (default: None)) – The format to use for writing the metadata of the SpatialData object. See more details in the documentation of SpatialData.write().

When using the methods write() and write_element(), the metadata is written automatically.

Write transformations to disk for a single element, or for all elements, without rewriting the data.

element_name (str | None (default: None)) – The name of the element to write. If None, write the transformations of all elements.

Dictionary of global attributes on this SpatialData object.

Operations on SpatialData objects such as subset(), query(), …, will pass the .attrs by reference. If you want to modify the .attrs without affecting the original object, you should either use copy.deepcopy(sdata.attrs) or eventually copy the SpatialData object using spatialdata.deepcopy().

Return images as a Dict of name to image data.

Return labels as a Dict of name to label data.

Path to the Zarr storage.

Return points as a Dict of name to point data.

An accessor to the query operations.

spatialdata.bounding_box_query, spatialdata.polygon_query

Return shapes as a Dict of name to shape data.

Return tables dictionary.

dict[str, AnnData] Either the empty dictionary or a dictionary with as values the strings representing the table names and as values the AnnData tables themselves.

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
SpatialData.init_from_elements()
```

Example 4 (unknown):
```unknown
SpatialData.get_annotated_regions()
```

Example 5 (unknown):
```unknown
SpatialData.get_instance_key_column()
```

Example 6 (unknown):
```unknown
SpatialData.get_region_key_column()
```

Example 7 (unknown):
```unknown
SpatialData.read()
```

Example 8 (python):
```python
SpatialData.update_annotated_regions_metadata()
```

Example 9 (unknown):
```unknown
SpatialData.aggregate()
```

Example 10 (unknown):
```unknown
SpatialData.delete_element_from_disk()
```

Example 11 (unknown):
```unknown
SpatialData.elements_are_self_contained()
```

Example 12 (unknown):
```unknown
SpatialData.elements_paths_in_memory()
```

Example 13 (unknown):
```unknown
SpatialData.elements_paths_on_disk()
```

Example 14 (unknown):
```unknown
SpatialData.filter_by_coordinate_system()
```

Example 15 (unknown):
```unknown
SpatialData.gen_elements()
```

Example 16 (unknown):
```unknown
SpatialData.gen_spatial_elements()
```

Example 17 (unknown):
```unknown
SpatialData.get()
```

Example 18 (unknown):
```unknown
SpatialData.get_attrs()
```

Example 19 (unknown):
```unknown
SpatialData.is_backed()
```

Example 20 (unknown):
```unknown
SpatialData.is_self_contained()
```

Example 21 (unknown):
```unknown
SpatialData.locate_element()
```

Example 22 (unknown):
```unknown
SpatialData.rename_coordinate_systems()
```

Example 23 (unknown):
```unknown
SpatialData.set_channel_names()
```

Example 24 (unknown):
```unknown
SpatialData.set_table_annotates_spatialelement()
```

Example 25 (unknown):
```unknown
SpatialData.subset()
```

Example 26 (unknown):
```unknown
SpatialData.transform_element_to_coordinate_system()
```

Example 27 (unknown):
```unknown
SpatialData.transform_to_coordinate_system()
```

Example 28 (unknown):
```unknown
SpatialData.validate_table_in_spatialdata()
```

Example 29 (unknown):
```unknown
SpatialData.write()
```

Example 30 (unknown):
```unknown
SpatialData.write_channel_names()
```

Example 31 (unknown):
```unknown
SpatialData.write_element()
```

Example 32 (python):
```python
SpatialData.write_metadata()
```

Example 33 (unknown):
```unknown
SpatialData.write_transformations()
```

Example 34 (unknown):
```unknown
SpatialData.attrs
```

Example 35 (unknown):
```unknown
SpatialData.images
```

Example 36 (unknown):
```unknown
SpatialData.labels
```

Example 37 (unknown):
```unknown
SpatialData.path
```

Example 38 (unknown):
```unknown
SpatialData.points
```

Example 39 (unknown):
```unknown
SpatialData.query
```

Example 40 (python):
```python
SpatialData.shapes
```

Example 41 (unknown):
```unknown
SpatialData.tables
```

Example 42 (unknown):
```unknown
anndata.AnnData
```

Example 43 (unknown):
```unknown
geopandas.GeoDataFrame
```

Example 44 (unknown):
```unknown
xarray.DataArray
```

Example 45 (unknown):
```unknown
Image2DModel
```

Example 46 (unknown):
```unknown
Image3DModel
```

Example 47 (unknown):
```unknown
Labels2DModel
```

Example 48 (unknown):
```unknown
Labels3DModel
```

Example 49 (unknown):
```unknown
PointsModel
```

Example 50 (unknown):
```unknown
ShapesModel
```

Example 51 (unknown):
```unknown
Image2DModel
```

Example 52 (unknown):
```unknown
Image3DModel
```

Example 53 (unknown):
```unknown
Labels2DModel
```

Example 54 (unknown):
```unknown
Labels3DModel
```

Example 55 (unknown):
```unknown
PointsModel
```

Example 56 (unknown):
```unknown
GeoDataFrame
```

Example 57 (unknown):
```unknown
ShapesModel
```

Example 58 (unknown):
```unknown
xarray.DataArray
```

Example 59 (unknown):
```unknown
datatree.DataTree
```

Example 60 (unknown):
```unknown
dask.dataframe.DataFrame
```

Example 61 (unknown):
```unknown
geopandas.GeoDataFrame
```

Example 62 (unknown):
```unknown
anndata.AnnData
```

Example 63 (unknown):
```unknown
GeoDataFrame
```

Example 64 (unknown):
```unknown
SpatialData
```

Example 65 (unknown):
```unknown
SpatialData
```

Example 66 (unknown):
```unknown
SpatialData
```

Example 67 (unknown):
```unknown
spatialdata.aggregate()
```

Example 68 (unknown):
```unknown
values_sdata
```

Example 69 (unknown):
```unknown
spatialdata.aggregate()
```

Example 70 (unknown):
```unknown
spatialdata.SpatialData.is_self_contained()
```

Example 71 (unknown):
```unknown
SpatialData
```

Example 72 (unknown):
```unknown
GeoDataFrame
```

Example 73 (unknown):
```unknown
GeoDataFrame
```

Example 74 (unknown):
```unknown
GeoDataFrame
```

Example 75 (unknown):
```unknown
GeoDataFrame
```

Example 76 (unknown):
```unknown
write_element()
```

Example 77 (unknown):
```unknown
write_element()
```

Example 78 (unknown):
```unknown
GeoDataFrame
```

Example 79 (unknown):
```unknown
SpatialElement
```

Example 80 (unknown):
```unknown
SpatialData
```

Example 81 (unknown):
```unknown
SpatialData
```

Example 82 (unknown):
```unknown
SpatialElement
```

Example 83 (unknown):
```unknown
SpatialElement
```

Example 84 (unknown):
```unknown
SpatialData
```

Example 85 (unknown):
```unknown
GeoDataFrame
```

Example 86 (unknown):
```unknown
SpatialData
```

Example 87 (unknown):
```unknown
SpatialData
```

Example 88 (python):
```python
zarr.convenience.consolidate_metadata()
```

Example 89 (unknown):
```unknown
SpatialData
```

Example 90 (unknown):
```unknown
SpatialData
```

Example 91 (unknown):
```unknown
SpatialData
```

Example 92 (unknown):
```unknown
sdata.write_element()
```

Example 93 (unknown):
```unknown
sdata.write_attrs()
```

Example 94 (unknown):
```unknown
spatialdata.SpatialData.is_self_contained()
```

Example 95 (unknown):
```unknown
RasterFormatV01
```

Example 96 (unknown):
```unknown
RasterFormatV02
```

Example 97 (unknown):
```unknown
RasterFormatV03
```

Example 98 (unknown):
```unknown
ShapesFormatV01
```

Example 99 (unknown):
```unknown
ShapesFormatV02
```

Example 100 (unknown):
```unknown
ShapesFormatV03
```

Example 101 (unknown):
```unknown
PointsFormatV01
```

Example 102 (unknown):
```unknown
PointsFormatV02
```

Example 103 (unknown):
```unknown
TablesFormatV01
```

Example 104 (unknown):
```unknown
TablesFormatV02
```

Example 105 (unknown):
```unknown
SpatialDataContainerFormatV01
```

Example 106 (unknown):
```unknown
SpatialDataContainerFormatV02
```

Example 107 (unknown):
```unknown
RasterFormatV01
```

Example 108 (unknown):
```unknown
RasterFormatV02
```

Example 109 (unknown):
```unknown
RasterFormatV03
```

Example 110 (unknown):
```unknown
ShapesFormatV01
```

Example 111 (unknown):
```unknown
ShapesFormatV02
```

Example 112 (unknown):
```unknown
ShapesFormatV03
```

Example 113 (unknown):
```unknown
PointsFormatV01
```

Example 114 (unknown):
```unknown
PointsFormatV02
```

Example 115 (unknown):
```unknown
TablesFormatV01
```

Example 116 (unknown):
```unknown
TablesFormatV02
```

Example 117 (unknown):
```unknown
SpatialDataContainerFormatV01
```

Example 118 (unknown):
```unknown
SpatialDataContainerFormatV02
```

Example 119 (unknown):
```unknown
SpatialData
```

Example 120 (unknown):
```unknown
[RasterFormatVXX(), ShapesFormatVXX(), PointsFormatVXX(), TablesFormatVXX()]
```

Example 121 (unknown):
```unknown
CurrentRasterFormat
```

Example 122 (unknown):
```unknown
CurrentShapesFormat
```

Example 123 (unknown):
```unknown
CurrentPointsFormat
```

Example 124 (unknown):
```unknown
CurrentTablesFormat
```

Example 125 (unknown):
```unknown
spatialdata._io.format.py
```

Example 126 (unknown):
```unknown
RasterFormatV01
```

Example 127 (unknown):
```unknown
RasterFormatV02
```

Example 128 (unknown):
```unknown
RasterFormatV03
```

Example 129 (unknown):
```unknown
ShapesFormatV01
```

Example 130 (unknown):
```unknown
ShapesFormatV02
```

Example 131 (unknown):
```unknown
ShapesFormatV03
```

Example 132 (unknown):
```unknown
PointsFormatV01
```

Example 133 (unknown):
```unknown
PointsFormatV02
```

Example 134 (unknown):
```unknown
TablesFormatV01
```

Example 135 (unknown):
```unknown
TablesFormatV02
```

Example 136 (unknown):
```unknown
SpatialDataContainerFormatV01
```

Example 137 (unknown):
```unknown
SpatialDataContainerFormatV02
```

Example 138 (unknown):
```unknown
RasterFormatV01
```

Example 139 (unknown):
```unknown
RasterFormatV02
```

Example 140 (unknown):
```unknown
RasterFormatV03
```

Example 141 (unknown):
```unknown
ShapesFormatV01
```

Example 142 (unknown):
```unknown
ShapesFormatV02
```

Example 143 (unknown):
```unknown
ShapesFormatV03
```

Example 144 (unknown):
```unknown
PointsFormatV01
```

Example 145 (unknown):
```unknown
PointsFormatV02
```

Example 146 (unknown):
```unknown
TablesFormatV01
```

Example 147 (unknown):
```unknown
TablesFormatV02
```

Example 148 (unknown):
```unknown
SpatialDataContainerFormatV01
```

Example 149 (unknown):
```unknown
SpatialDataContainerFormatV02
```

Example 150 (unknown):
```unknown
SpatialData.write()
```

Example 151 (unknown):
```unknown
SpatialDataContainerFormatV01
```

Example 152 (unknown):
```unknown
SpatialDataContainerFormatV02
```

Example 153 (unknown):
```unknown
SpatialData
```

Example 154 (unknown):
```unknown
SpatialData.write()
```

Example 155 (unknown):
```unknown
write_element()
```

Example 156 (unknown):
```unknown
copy.deepcopy(sdata.attrs)
```

Example 157 (unknown):
```unknown
spatialdata.deepcopy()
```

Example 158 (unknown):
```unknown
>>> sdata.query.bounding_box_query(...)
>>> sdata.query.polygon_query(...)
```

Example 159 (unknown):
```unknown
spatialdata.bounding_box_query
```

Example 160 (unknown):
```unknown
spatialdata.polygon_query
```

Example 161 (unknown):
```unknown
SpatialData
```

Example 162 (unknown):
```unknown
SpatialData.init_from_elements()
```

Example 163 (unknown):
```unknown
SpatialData.get_annotated_regions()
```

Example 164 (unknown):
```unknown
SpatialData.get_instance_key_column()
```

Example 165 (unknown):
```unknown
SpatialData.get_region_key_column()
```

Example 166 (unknown):
```unknown
SpatialData.read()
```

Example 167 (python):
```python
SpatialData.update_annotated_regions_metadata()
```

Example 168 (unknown):
```unknown
SpatialData.aggregate()
```

Example 169 (unknown):
```unknown
SpatialData.delete_element_from_disk()
```

Example 170 (unknown):
```unknown
SpatialData.elements_are_self_contained()
```

Example 171 (unknown):
```unknown
SpatialData.elements_paths_in_memory()
```

Example 172 (unknown):
```unknown
SpatialData.elements_paths_on_disk()
```

Example 173 (unknown):
```unknown
SpatialData.filter_by_coordinate_system()
```

Example 174 (unknown):
```unknown
SpatialData.gen_elements()
```

Example 175 (unknown):
```unknown
SpatialData.gen_spatial_elements()
```

Example 176 (unknown):
```unknown
SpatialData.get()
```

Example 177 (unknown):
```unknown
SpatialData.get_attrs()
```

Example 178 (unknown):
```unknown
SpatialData.is_backed()
```

Example 179 (unknown):
```unknown
SpatialData.is_self_contained()
```

Example 180 (unknown):
```unknown
SpatialData.locate_element()
```

Example 181 (unknown):
```unknown
SpatialData.rename_coordinate_systems()
```

Example 182 (unknown):
```unknown
SpatialData.set_channel_names()
```

Example 183 (unknown):
```unknown
SpatialData.set_table_annotates_spatialelement()
```

Example 184 (unknown):
```unknown
SpatialData.subset()
```

Example 185 (unknown):
```unknown
SpatialData.transform_element_to_coordinate_system()
```

Example 186 (unknown):
```unknown
SpatialData.transform_to_coordinate_system()
```

Example 187 (unknown):
```unknown
SpatialData.validate_table_in_spatialdata()
```

Example 188 (unknown):
```unknown
SpatialData.write()
```

Example 189 (unknown):
```unknown
SpatialData.write_channel_names()
```

Example 190 (unknown):
```unknown
SpatialData.write_element()
```

Example 191 (python):
```python
SpatialData.write_metadata()
```

Example 192 (unknown):
```unknown
SpatialData.write_transformations()
```

Example 193 (unknown):
```unknown
SpatialData.attrs
```

Example 194 (unknown):
```unknown
SpatialData.images
```

Example 195 (unknown):
```unknown
SpatialData.labels
```

Example 196 (unknown):
```unknown
SpatialData.path
```

Example 197 (unknown):
```unknown
SpatialData.points
```

Example 198 (unknown):
```unknown
SpatialData.query
```

Example 199 (python):
```python
SpatialData.shapes
```

Example 200 (unknown):
```unknown
SpatialData.tables
```

---
