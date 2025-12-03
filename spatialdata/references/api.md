# Spatialdata - Api

**Pages:** 26

---

## 

**URL:** https://spatialdata.scverse.org/en/stable/_sources/api/transformations.md

---

## 

**URL:** https://spatialdata.scverse.org/en/stable/_sources/api/models.md

---

## 

**URL:** https://spatialdata.scverse.org/en/stable/_sources/api/operations.md

---

## Transformations — spatialdata

**URL:** https://spatialdata.scverse.org/en/stable/api/transformations.html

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

---

## 

**URL:** https://spatialdata.scverse.org/en/stable/_sources/api/transformations_utils.md

---

## 

**URL:** https://spatialdata.scverse.org/en/stable/_sources/api/models_utils.md

---

## 

**URL:** https://spatialdata.scverse.org/en/stable/_sources/api/io.md

---

## Models utils — spatialdata

**URL:** https://spatialdata.scverse.org/en/stable/api/models_utils.html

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

---

## Operations — spatialdata

**URL:** https://spatialdata.scverse.org/en/stable/api/operations.html

**Contents:**
- Operations
- Contents
- Operations#

Operations on SpatialData objects.

Query a SpatialData object or SpatialElement within a bounding box.

This function can also be accessed as a method of a SpatialData object, via sdata.query.bounding_box(...), without specifying element.

element (DataArray | DataTree | GeoDataFrame | DataFrame | SpatialData) – The SpatialElement or SpatialData object to query.

axes (tuple[str, ...]) – The axes min_coordinate and max_coordinate refer to.

min_coordinate (list[int | float] | ndarray[tuple[int, ...], dtype[floating[Any]]]) – The upper left hand corners of the bounding boxes (i.e., minimum coordinates along all dimensions). Shape: (n_boxes, n_axes) or (n_axes,) for a single box.

max_coordinate (list[int | float] | ndarray[tuple[int, ...], dtype[floating[Any]]]) – The lower right hand corners of the bounding boxes (i.e., the maximum coordinates along all dimensions). Shape: (n_boxes, n_axes)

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

[Deprecated] (labels) – This argument is now ignored and will be removed. Please filter the SpatialData object before calling this function.

[Deprecated] – This argument is now ignored and will be removed. Please filter the SpatialData object before calling this function.

[Deprecated] – This argument is now ignored and will be removed. Please filter the SpatialData object before calling this function.

[Deprecated] – This argument is now ignored and will be removed. Please filter the SpatialData object before calling this function.

DataArray | DataTree | GeoDataFrame | DataFrame | SpatialData | None

: The queried SpatialData object or SpatialElement containing the requested data. Eventual empty Elements are omitted by the SpatialData object.

: The queried SpatialData object or SpatialElement containing the requested data. Eventual empty Elements are omitted by the SpatialData object.

Here is an example for multipolygon use case. If you have a sequence of polygons/multipolygons, in particular a GeoDataFrame, and you want to query the data that belongs to any one of these shapes, you can call this function to the multipolygon obtained by merging all the polygons. To merge you can use a unary union.

Get the values from the element, from any location: df columns, obs or var columns (table).

value_key (str | list[str]) – Name of the column/channel name to get the values from

element (Union[DataArray, DataTree, GeoDataFrame, DataFrame, AnnData, None] (default: None)) – SpatialElement object or AnnData table; either element or (sdata, element_name) must be provided

sdata (Optional[SpatialData] (default: None)) – SpatialData object; either element or (sdata, element_name) must be provided

element_name (Optional[str] (default: None)) – Name of the element; either element or (sdata, element_name) must be provided. In case of element being an AnnData table, element_name can also be provided to subset the AnnData table to only include those rows annotating the element_name.

table_name (Optional[str] (default: None)) – Name of the table to get the values from.

table_layer (Optional[str] (default: None)) – Layer of the table to get the values from. If None, the values are taken from X.

return_obsm_as_is (bool (default: False)) – In case the value is in obsm the value of the key can be returned as is if return_obsm_as_is is True, otherwise creates a dataframe and returns it.

DataFrame | ndarray[tuple[int, ...], dtype[floating[Any]]]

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

sdata (Optional[SpatialData] (default: None)) – SpatialData object containing all the elements and tables. This parameter can be None; in such case the both the names and values for the elements and the table must be provided.

spatial_element_names (Union[list[str], str, None] (default: None)) – Required. The name(s) of the spatial elements to be joined with the table. If a list of names, and if sdata isNone, the indices must match with the list of SpatialElements passed on by the argument elements.

None, the indices must match with the list of SpatialElements passed on by the argument elements.

spatial_elements (Union[DataArray, DataTree, GeoDataFrame, DataFrame, list[DataArray | DataTree | GeoDataFrame | DataFrame], None] (default: None)) – This parameter should be speficied exactly when sdata is None. The SpatialElement(s) to be joined with the table. In case of a list of SpatialElements the indices must match exactly with the indices in the list of spatial_element_name.

table_name (Optional[str] (default: None)) – The name of the table to join with the spatial elements. Optional, table can be provided instead.

table (Optional[AnnData] (default: None)) – The table to join with the spatial elements. When sdata is not None, table_name can be used instead.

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

table (Optional[AnnData] (default: None)) – The table to join with the spatial elements. Has precedence over table_name.

table_name (str) – The name of the table to join with the SpatialData object if table is not provided. If table is provided, table_name is used to name the table in the returned SpatialData object.

how (Literal['left', 'left_exclusive', 'inner', 'right', 'right_exclusive'] (default: 'right')) – The type of join to perform. See spatialdata.join_spatialelement_table(). Default is “right”.

Concatenate a list of spatial data objects.

sdatas (Iterable[SpatialData] | dict[str, SpatialData]) – The spatial data objects to concatenate. The names of the elements across the SpatialData objects must be unique. If they are not unique, you can pass a dictionary with the suffixes as keys and the spatial data objects as values. This will rename the names of each SpatialElement to ensure uniqueness of names across SpatialData objects. See more on the notes.

region_key (Optional[str] (default: None)) – The key to use for the region column in the concatenated object. If None and all region_keys are the same, the region_key is used.

instance_key (Optional[str] (default: None)) – The key to use for the instance column in the concatenated object. If None and all instance_keys are the same, the instance_key is used.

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

transformation (Optional[BaseTransformation] (default: None)) – The transformation to apply to the element. This parameter can be used only when maintain_positioning=True, otherwise to_coordinate_system must be used.

maintain_positioning (bool (default: False)) – The default and recommended behavior is to leave this parameter to False. If True, in the transformed element, each transformation that was present in the original element will beprepended with the inverse of the transformation used to transform the data (i.e. the current transformation for which .transform() is called). In this way the data is transformed but the positioning (for each coordinate system) is maintained. A use case is changing the orientation/scale/etc. of the data but keeping the alignment of the data within each coordinate system. If False, the data is transformed and the positioning changes; only the coordinate system in which thedata is transformed to is kept. For raster data, the translation part of the transformation is assigned to the element (see Notes below for more details). Furthermore, for raster data, the returned object will have a translation to take into account for the pixel (0, 0) position. Also, rotated raster data will be padded in the corners with a black color, such padding will be reflected into the rotation. Please see notes for more details of how this parameter interact with xarray.DataArray for raster data.

The default and recommended behavior is to leave this parameter to False.

prepended with the inverse of the transformation used to transform the data (i.e. the current transformation for which .transform() is called). In this way the data is transformed but the positioning (for each coordinate system) is maintained. A use case is changing the orientation/scale/etc. of the data but keeping the alignment of the data within each coordinate system.

data is transformed to is kept. For raster data, the translation part of the transformation is assigned to the element (see Notes below for more details). Furthermore, for raster data, the returned object will have a translation to take into account for the pixel (0, 0) position. Also, rotated raster data will be padded in the corners with a black color, such padding will be reflected into the rotation. Please see notes for more details of how this parameter interact with xarray.DataArray for raster data.

to_coordinate_system (Optional[str] (default: None)) – The coordinate system to which the data should be transformed. The coordinate system must be present in the element.

: SpatialElement: Transformed SpatialElement.

: SpatialElement: Transformed SpatialElement.

An affine transformation contains a linear transformation and a translation. For raster types, only the linear transformation is applied to the data (e.g. the data is rotated or resized), but not the translation part. This means that calling Translation(…).transform(raster_element) will have the same effect as pre-pending the translation to each transformation of the raster element (if maintain_positioning=True), or assigning this translation to the element in the new coordinate system (if maintain_positioning=False). Analougous considerations apply to the black corner padding due to the rotation part of the transformation. We are considering to change this behavior by letting translations modify the coordinates stored with xarray.DataArray; this is tracked here: scverse/spatialdata#308

Rasterize a SpatialData object or a SpatialElement (image, labels, points, shapes).

data (SpatialData | DataArray | DataTree | GeoDataFrame | DataFrame | str) – The SpatialData object or SpatialElement to rasterize. In alternative, the name of the SpatialElement in the SpatialData object, when the SpatialData object is passed to values_sdata.

axes (tuple[str, ...]) – The axes that min_coordinate and max_coordinate refer to.

min_coordinate (list[int | float] | ndarray[tuple[int, ...], dtype[floating[Any]]]) – The minimum coordinates of the bounding box.

max_coordinate (list[int | float] | ndarray[tuple[int, ...], dtype[floating[Any]]]) – The maximum coordinates of the bounding box.

target_coordinate_system (str) – The coordinate system in which we define the bounding box. This will also be the coordinate system of the produced rasterized image.

target_unit_to_pixels (Optional[float] (default: None)) – The number of pixels per unit that the target image should have. It is mandatory to specify precisely one of the following options: target_unit_to_pixels, target_width, target_height, target_depth.

target_width (Optional[float] (default: None)) – The width of the target image in units. It is mandatory to specify precisely one of the following options: target_unit_to_pixels, target_width, target_height, target_depth.

target_height (Optional[float] (default: None)) – The height of the target image in units. It is mandatory to specify precisely one of the following options: target_unit_to_pixels, target_width, target_height, target_depth.

target_depth (Optional[float] (default: None)) – The depth of the target image in units. It is mandatory to specify precisely one of the following options: target_unit_to_pixels, target_width, target_height, target_depth.

sdata (Optional[SpatialData] (default: None)) – SpatialData object containing the values to aggregate if value_key refers to values from a table. Must be None when data is a SpatialData object.

value_key (Optional[str] (default: None)) – Name of the column containing the values to aggregate; can refer both to numerical or categorical values. The key can be: the name of a column(s) in the dataframe (Dask DataFrame for points or GeoDataFrame for shapes); the name of obs column(s) in the associated AnnData table (for points, shapes, and labels); the name of a var(s), referring to the column(s) of the X matrix in the table (for points, shapes, and labels). See the notes for more details on the default behavior. Must be None when data is a SpatialData object.

Name of the column containing the values to aggregate; can refer both to numerical or categorical values.

the name of a column(s) in the dataframe (Dask DataFrame for points or GeoDataFrame for shapes);

the name of obs column(s) in the associated AnnData table (for points, shapes, and labels);

the name of a var(s), referring to the column(s) of the X matrix in the table (for points, shapes, and labels).

See the notes for more details on the default behavior. Must be None when data is a SpatialData object.

table_name (Optional[str] (default: None)) – The table optionally containing the value_key and the name of the table in the returned SpatialData object. Must be None when data is a SpatialData object, otherwise it assumes the default value of 'table'.

return_regions_as_labels (bool (default: False)) – By default, single-scale images of shape (c, y, x) are returned. If True, returns labels, shapes and points as labels of shape (y, x) as opposed to an image of shape (c, y, x). Images are always returned as images, and multiscale raster data is always returned as single-scale data.

agg_func (Union[str, Reduction, None] (default: None)) – Available only when rasterizing points and shapes. A reduction function from datashader (its name, or a Callable). See the notes for more details on the default behavior. Must be None when data is a SpatialData object.

return_single_channel (Optional[bool] (default: None)) – Only used when rasterizing points and shapes and when value_key refers to a categorical column. If False, each category will be rasterized in a separate channel.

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

value_key (Union[list[str], str, None] (default: None)) – The key(s) (obs columns/var names) in the table that will be used to rasterize the bins. If None, all the var names will be used, and the returned object will be lazily constructed. Ignored if return_region_as_labels is True.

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

radius (Union[float, ndarray[tuple[int, ...], dtype[floating[Any]]], None] (default: None)) – Radius/radii for the circles. For points elements, radius can either be specified as an argument, or be a columnof the dataframe. For non-points elements, radius must be None.

of the dataframe. For non-points elements, radius must be None.

: The approximated circles/spheres.

: The approximated circles/spheres.

The approximation is done by computing the centroids and the area/volume of the geometries. The geometries are then replaced by circles/spheres with the same centroids and area/volume.

Convert a set of geometries (2D labels, 2D shapes) to approximated 2D polygons/multypolygons.

For optimal performance when converting rasters (xarray.DataArray or datatree.DataTree) to polygons, it is recommended to configure Dask to use ‘processes’ rather than ‘threads’. For example, you can set this configuration with:

data (DataArray | DataTree | GeoDataFrame | DataFrame) – The SpatialElement representing the geometries to approximate as 2D polygons/multipolygons.

buffer_resolution (Optional[int] (default: None)) – Used only when constructing polygons from circles. Value of the resolution parement for the buffer() internal call.

: The approximated 2D polygons/multipolygons in the specified coordinate system.

: The approximated 2D polygons/multipolygons in the specified coordinate system.

Aggregate values by given region.

values_sdata (Optional[SpatialData] (default: None)) – SpatialData object containing the values to aggregate: if None, values must be a SpatialElement; if not None, values must be a string.

values (DataFrame | GeoDataFrame | DataArray | DataTree | str) – The values to aggregate: if values_sdata is None, must be a SpatialElement, otherwise must be a string specifying the name of the SpatialElement in values_sdata

by_sdata (Optional[SpatialData] (default: None)) – Regions to aggregate by: if None, by must be a SpatialElement; if not None, by must be a string.

by (GeoDataFrame | DataArray | DataTree | str) – The regions to aggregate by: if by_sdata is None, must be a SpatialElement, otherwise must be a string specifying the name of the SpatialElement in by_sdata

value_key (Union[list[str], str, None] (default: None)) – Name (or list of names) of the columns containing the values to aggregate; can refer both to numerical or categorical values. If the values are categorical, value_key can’t be a list. The key can be: the name of a column(s) in the dataframe (Dask DataFrame for points or GeoDataFrame for shapes); the name of obs column(s) in the associated AnnData table (for points, shapes and labels); the name of a var(s), referring to the column(s) of the X matrix in the table (for points, shapes and labels). If nothing is passed here, it defaults to the equivalent of a column of ones. Defaults to FEATURE_KEY for points (if present).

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

table_name (Optional[str] (default: None)) – The table optionally containing the value_key and the name of the table in the returned SpatialData object.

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

depth (Union[int, tuple[int, ...], dict[int, int], None] (default: None)) – Specifies the overlap between chunks, i.e. the number of elements that each chunk should share with its neighboring chunks. If not None, distributed processing will be achieved with dask.array.map_overlap(), otherwise with dask.array.map_blocks().

chunks (Optional[tuple[tuple[int, ...], ...]] (default: None)) – Chunk shape of resulting blocks if the callable does not preserve the data shape. For example, if the input block has shape: (3,100,100) and the resulting block after the map_raster call has shape: (1, 100,100), the argument chunks should be passed accordingly. Passed to dask.array.map_overlap() or dask.array.map_blocks(). Ignored if blockwise is False.

c_coords (Union[Iterable[int], Iterable[str], None] (default: None)) – The channel coordinates for the output data. If not provided, the channel coordinates of the input data are used. If the callable func is expected to change the number of channel coordinates, this argument should be provided, otherwise will default to range(len(output_coords)).

dims (Optional[tuple[str, ...]] (default: None)) – The dimensions of the output data. If not provided, the dimensions of the input data are used. It must be specified if the callable changes the data dimensions, e.g. ('c', 'y', 'x') -> ('y', 'x').

transformations (Optional[dict[str, Any]] (default: None)) – The transformations of the output data. If not provided, the transformations of the input data are copied to the output data. It should be specified if the callable changes the data transformations.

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

attr (Optional[str] (default: None)) – If None, return the data of the pyramid level as a DataArray, if not None, return the specified attribute within the DataArray data.

n (Optional[int] (default: None)) – If not None, return only the n pyramid level.

Union[list[Any], Any]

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

**Examples:**

Example 1 (unknown):
```unknown
>>> import dask
>>> dask.config.set(scheduler='processes')
```

Example 2 (unknown):
```unknown
>>> sanitize_name("my@invalid#name")
'my_invalid_name'
>>> sanitize_name("__private")
'private'
>>> sanitize_name("_index", is_dataframe_column=True)
'index'
```

Example 3 (unknown):
```unknown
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

---

## References — spatialdata

**URL:** https://spatialdata.scverse.org/en/stable/references.html

**Contents:**
- References
- References#

Luca Marconato, Giovanni Palla, Kevin A. Yamauchi, Isaac Virshup, Elyas Heidari, Tim Treis, Wouter-Michiel Vierdag, Marcella Toth, Sonja Stockhaus, Rahul B. Shrestha, Benjamin Rombaut, Lotte Pollaris, Laurens Lehner, Harald Vöhringer, Ilia Kats, Yvan Saeys, Sinem K. Saka, Wolfgang Huber, Moritz Gerstung, Josh Moore, Fabian J. Theis, and Oliver Stegle. SpatialData: an open and universal data framework for spatial omics. Nature Methods, March 2024. doi:10.1038/s41592-024-02212-x.

---

## Datasets — spatialdata

**URL:** https://spatialdata.scverse.org/en/stable/api/datasets.html

**Contents:**
- Datasets
- Contents
- Datasets#

Convenience small datasets

length (int (default: 512)) – Length of the image/labels.

n_points (int (default: 200)) – Number of points to generate.

n_shapes (int (default: 5)) – Number of max shapes to generate. At most, as if overlapping they will be discarded

extra_coord_system (Optional[str] (default: None)) – Extra coordinate space on top of the standard global coordinate space. Will have only identity transform.

n_channels (int (default: 3)) – Number of channels of the image

: SpatialData object with blobs dataset.

: SpatialData object with blobs dataset.

Return the blobs dataset with the desired element annotated by the table.

name (Literal['blobs_labels', 'blobs_multiscale_labels', 'blobs_circles', 'blobs_polygons', 'blobs_multipolygons']) – Name of the element to annotate. One of “blobs_labels”, “blobs_multiscale_labels”, “blobs_circles”, “blobs_polygons”, “blobs_multipolygons”.

: SpatialData object with the desired element annotated by the table.

: SpatialData object with the desired element annotated by the table.

Transformations utils

---

## Models — spatialdata

**URL:** https://spatialdata.scverse.org/en/stable/api/models.html

**Contents:**
- Models
- Contents
- Models#

The elements (building-blocks) that constitute SpatialData.

Validate (or parse) raster data.

data (ndarray[tuple[int, ...], dtype[floating[Any]]] | DataArray | Array) – Data to validate (or parse). The shape of the data should be c(z)yx for 2D (3D) images and (z)yx for 2D ( 3D) labels. If you have a 2D image with shape yx, you can use numpy.expand_dims() (or an equivalent function) to add a channel dimension.

dims (Optional[Sequence[str]] (default: None)) – Dimensions of the data (e.g. [‘c’, ‘y’, ‘x’] for 2D image data). If the data is a xarray.DataArray, the dimensions can also be inferred from the data. If the dimensions are not in the order (c)(z)yx, the data will be transposed to match the order.

c_coords (str | list[str] | None) – Channel names of image data. Must be equal to the length of dimension ‘c’. Only supported for Image models.

transformations (Optional[dict[str, BaseTransformation]] (default: None)) – Dictionary of transformations to apply to the data. The key is the name of the target coordinate system, the value is the transformation to apply. By default, a single Identity transformation mapping to the "global" coordinate system is applied.

scale_factors (Optional[Sequence[dict[str, int] | int]] (default: None)) – Scale factors to apply to construct a multiscale image (datatree.DataTree). If None, a xarray.DataArray is returned instead. Importantly, each scale factor is relative to the previous scale factor. For example, if the scale factors are [2, 2, 2], the returned multiscale image will have 4 scales. The original image and then the 2x, 4x and 8x downsampled images.

method (Optional[Methods] (default: None)) – Method to use for multiscale downsampling (default is 'nearest'). Please refer to multiscale_spatial_image.to_multiscale for details.n Note (advanced): the default choice ('nearest') will keep the original scale lazy and compute each downscaled version. On the other hand 'xarray_coarsen' will compute each scale lazily (this implies that each scale will be recomputed each time it is accessed unless .persist() is manually called to cache the intermediate results). Please refer direclty to the source code of to_multiscale() in the multiscale-spatial-image for precise information on how this is handled.

chunks (Union[int, tuple[int, ...], tuple[tuple[int, ...], ...], Mapping[Any, None | int | tuple[int, ...]], None] (default: None)) – Chunks to use for dask array.

kwargs (Any) – Additional arguments for to_spatial_image(). In particular the c_coords kwargs argument (an iterable) can be used to set the channel coordinates for image data. c_coords is not available for labels data as labels do not have channels.

: xarray.DataArray or datatree.DataTree

: xarray.DataArray or datatree.DataTree

If you have an image with 3 or 4 channels and you want to interpret it as an RGB or RGB(A) image, you can use the c_coords argument to specify the channel coordinates as ["r", "g", "b"] or ["r", "g", "b", "a"].

You can also pass the rgb argument to kwargs to automatically set the c_coords to ["r", "g", "b"]. Please refer to to_spatial_image() for more information. Note: if you set rgb=None in kwargs, 3-4 channel images will be interpreted automatically as RGB(A) images.

data (Any) – Data to validate.

ValueError – If data is not valid.

Validate (or parse) raster data.

data (ndarray[tuple[int, ...], dtype[floating[Any]]] | DataArray | Array) – Data to validate (or parse). The shape of the data should be c(z)yx for 2D (3D) images and (z)yx for 2D ( 3D) labels. If you have a 2D image with shape yx, you can use numpy.expand_dims() (or an equivalent function) to add a channel dimension.

dims (Optional[Sequence[str]] (default: None)) – Dimensions of the data (e.g. [‘c’, ‘y’, ‘x’] for 2D image data). If the data is a xarray.DataArray, the dimensions can also be inferred from the data. If the dimensions are not in the order (c)(z)yx, the data will be transposed to match the order.

c_coords (str | list[str] | None) – Channel names of image data. Must be equal to the length of dimension ‘c’. Only supported for Image models.

transformations (Optional[dict[str, BaseTransformation]] (default: None)) – Dictionary of transformations to apply to the data. The key is the name of the target coordinate system, the value is the transformation to apply. By default, a single Identity transformation mapping to the "global" coordinate system is applied.

scale_factors (Optional[Sequence[dict[str, int] | int]] (default: None)) – Scale factors to apply to construct a multiscale image (datatree.DataTree). If None, a xarray.DataArray is returned instead. Importantly, each scale factor is relative to the previous scale factor. For example, if the scale factors are [2, 2, 2], the returned multiscale image will have 4 scales. The original image and then the 2x, 4x and 8x downsampled images.

method (Optional[Methods] (default: None)) – Method to use for multiscale downsampling (default is 'nearest'). Please refer to multiscale_spatial_image.to_multiscale for details.n Note (advanced): the default choice ('nearest') will keep the original scale lazy and compute each downscaled version. On the other hand 'xarray_coarsen' will compute each scale lazily (this implies that each scale will be recomputed each time it is accessed unless .persist() is manually called to cache the intermediate results). Please refer direclty to the source code of to_multiscale() in the multiscale-spatial-image for precise information on how this is handled.

chunks (Union[int, tuple[int, ...], tuple[tuple[int, ...], ...], Mapping[Any, None | int | tuple[int, ...]], None] (default: None)) – Chunks to use for dask array.

kwargs (Any) – Additional arguments for to_spatial_image(). In particular the c_coords kwargs argument (an iterable) can be used to set the channel coordinates for image data. c_coords is not available for labels data as labels do not have channels.

: xarray.DataArray or datatree.DataTree

: xarray.DataArray or datatree.DataTree

If you have an image with 3 or 4 channels and you want to interpret it as an RGB or RGB(A) image, you can use the c_coords argument to specify the channel coordinates as ["r", "g", "b"] or ["r", "g", "b", "a"].

You can also pass the rgb argument to kwargs to automatically set the c_coords to ["r", "g", "b"]. Please refer to to_spatial_image() for more information. Note: if you set rgb=None in kwargs, 3-4 channel images will be interpreted automatically as RGB(A) images.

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

data (Any) – Data to validate.

ValueError – If data is not valid.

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

data (GeoDataFrame) – geopandas.GeoDataFrame to validate.

Check that the Shapes element is either composed of Point or Polygon/MultiPolygon.

gdf (GeoDataFrame) – The Shapes element.

ValueError – When the geometry column composing the object does not satisfy the type requirements.

This function is not called by ShapesModel.validate() because computing the unique types by default could be expensive.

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

data (DataFrame) – dask.dataframe.core.DataFrame to validate.

Parse the anndata.AnnData to be compatible with the model.

adata (AnnData) – The AnnData object.

region (Union[list[str], str, None] (default: None)) – Region(s) to be used.

region_key (Optional[str] (default: None)) – Key in adata.obs that specifies the region.

instance_key (Optional[str] (default: None)) – Key in adata.obs that specifies the instance.

overwrite_metadata (bool (default: False)) – If True, the region, region_key and instance_key metadata will be overwritten.

data (AnnData) – The data to validate.

: The validated data.

: The validated data.

---

## Data formats (advanced) — spatialdata

**URL:** https://spatialdata.scverse.org/en/stable/api/data_formats.html

**Contents:**
- Data formats (advanced)
- Contents
- Data formats (advanced)#

The SpatialData format is defined as a set of versioned subclasses of spatialdata._io.format.SpatialDataFormat, one per type of element. These classes are useful to ensure backward compatibility whenever a major version change is introduced. We also provide pointers to the latest format.

alias of RasterFormatV02

Bases: SpatialDataFormat

Formatter for raster data.

Not ideal. Stores should remain hidden TODO: could also check dimension_separator

Validate that a list of dicts contains a ‘scale’ transformation.

Raises ValueError if no ‘scale’ found or doesn’t match ndim :type ndim: int :param ndim:Number of image dimensions.

alias of ShapesFormatV02

Bases: SpatialDataFormat

Formatter for shapes.

Not ideal. Stores should remain hidden TODO: could also check dimension_separator

Validates that a list of dicts contains a ‘scale’ transformation

Raises ValueError if no ‘scale’ found or doesn’t match ndim.

ndim (int) – Number of image dimensions.

Bases: SpatialDataFormat

Formatter for shapes.

Not ideal. Stores should remain hidden TODO: could also check dimension_separator

Validates that a list of dicts contains a ‘scale’ transformation

Raises ValueError if no ‘scale’ found or doesn’t match ndim.

ndim (int) – Number of image dimensions.

alias of PointsFormatV01

Bases: SpatialDataFormat

Formatter for points.

Not ideal. Stores should remain hidden TODO: could also check dimension_separator

Validates that a list of dicts contains a ‘scale’ transformation

Raises ValueError if no ‘scale’ found or doesn’t match ndim.

ndim (int) – Number of image dimensions.

alias of TablesFormatV01

Bases: SpatialDataFormat

Formatter for the table.

Not ideal. Stores should remain hidden TODO: could also check dimension_separator

Validates that a list of dicts contains a ‘scale’ transformation

Raises ValueError if no ‘scale’ found or doesn’t match ndim.

ndim (int) – Number of image dimensions.

---

## Transformations utils — spatialdata

**URL:** https://spatialdata.scverse.org/en/stable/api/transformations_utils.html

**Contents:**
- Transformations utils
- Contents
- Transformations utils#

Get the transformation/s of an element.

element (DataArray | DataTree | GeoDataFrame | DataFrame) – The element.

to_coordinate_system (Optional[str] (default: None)) – The coordinate system to which the transformation should be returned. If None and get_all=False returns the transformation from the ‘global’ coordinate system (default system). If None and get_all=True returns all transformations.

The coordinate system to which the transformation should be returned.

If None and get_all=False returns the transformation from the ‘global’ coordinate system (default system).

If None and get_all=True returns all transformations.

get_all (bool (default: False)) – If True, all transformations are returned. If True, to_coordinate_system needs to be None.

Union[BaseTransformation, dict[str, BaseTransformation]]

: The transformation, if to_coordinate_system is not None, otherwise a dictionary of transformations to all the coordinate systems.

: The transformation, if to_coordinate_system is not None, otherwise a dictionary of transformations to all the coordinate systems.

Set a transformation/s to an element, in-memory or to disk.

element (DataArray | DataTree | GeoDataFrame | DataFrame) – The element to set the transformation/s to.

transformation (Union[BaseTransformation, dict[str, BaseTransformation]]) – The transformation/s to set.

to_coordinate_system (Optional[str] (default: None)) – The coordinate system to set the transformation/s to. If None and set_all=False sets the transformation to the ‘global’ coordinate system (default system). If None and set_all=True sets all transformations.

The coordinate system to set the transformation/s to.

If None and set_all=False sets the transformation to the ‘global’ coordinate system (default system).

If None and set_all=True sets all transformations.

set_all (bool (default: False)) – If True, all transformations are set. If False, only the transformation to the specified coordinate system is set. If True, to_coordinate_system needs to be None.

write_to_sdata (Optional[SpatialData] (default: None)) – The SpatialData object to set the transformation/s to. If None, the transformation/s are set in-memory. If not None, the element needs to belong to the SpatialData object, and the SpatialData object needs to be backed.

Remove a transformation/s from an element, in-memory or from disk.

element (DataArray | DataTree | GeoDataFrame | DataFrame) – The element to remove the transformation/s from.

to_coordinate_system (Optional[str] (default: None)) – The coordinate system to remove the transformation/s from. If None, all transformations are removed. If None and remove_all=False removes the transformation from the ‘global’ coordinate system(default system). If None and remove_all=True removes all transformations.

The coordinate system to remove the transformation/s from. If None, all transformations are removed.

If None and remove_all=True removes all transformations.

remove_all (bool (default: False)) – If True, all transformations are removed. If True, to_coordinate_system needs to be None.

write_to_sdata (Optional[SpatialData] (default: None)) – The SpatialData object to remove the transformation/s from. If None, the transformation/s are removed in-memory. If not None, the element needs to belong to the SpatialData object, and the SpatialData object needs to be backed.

Get the transformation to map a coordinate system (intrinsic or extrinsic) to another one.

source_coordinate_system (Union[DataArray, DataTree, GeoDataFrame, DataFrame, str]) – The source coordinate system. Can be a SpatialElement (intrinsic coordinate system) or a string (extrinsic coordinate system).

target_coordinate_system (Union[DataArray, DataTree, GeoDataFrame, DataFrame, str]) – The target coordinate system. Can be a SpatialElement (intrinsic coordinate system) or a string (extrinsic coordinate system).

shortest_path (bool (default: True)) – Whether to return the shortest paths when multiple paths are found between the coordinate systems and a single shortest path is found. If False, an error is raised when multiple paths exist. The same error is raised if True, but multiple paths of the same shortest lenghts are found.

: The transformation to map the source coordinate system to the target coordinate system.

: The transformation to map the source coordinate system to the target coordinate system.

Get a similarity transformation between two lists of (n >= 3) landmarks.

Note that landmarks are assumed to be in the same space.

references_coords (Union[GeoDataFrame, DataFrame]) – landmarks annotating the reference element. Must be a valid element describing points or circles.

moving_coords (Union[GeoDataFrame, DataFrame]) – landmarks annotating the moving element. Must be a valid element describing points or circles.

: The Affine transformation that maps the moving element to the reference element.

: The Affine transformation that maps the moving element to the reference element.

If you save the landmark points using napari_spatialdata, they will be alredy saved as circles. Here is an example on how to call this function on two sets of numpy arrays describing x, y coordinates. >>> import numpy as np >>> from spatialdata.models import PointsModel >>> from spatialdata.transformations import get_transformation_between_landmarks >>> points_moving = np.array([[0, 0], [1, 1], [2, 2]]) >>> points_reference = np.array([[0, 0], [10, 10], [20, 20]]) >>> moving_coords = PointsModel(points_moving) >>> references_coords = PointsModel(points_reference) >>> transformation = get_transformation_between_landmarks(references_coords, moving_coords)

Maps a moving object into a reference object using two lists of (n >= 3) landmarks.

This returns the transformations that enable this mapping and optionally saves them, to map to a new shared coordinate system.

references_coords (Union[GeoDataFrame, DataFrame]) – landmarks annotating the reference element. Must be a valid element describing points or circles.

moving_coords (Union[GeoDataFrame, DataFrame]) – landmarks annotating the moving element. Must be a valid element describing points or circles.

reference_element (DataArray | DataTree | GeoDataFrame | DataFrame) – the reference element.

moving_element (DataArray | DataTree | GeoDataFrame | DataFrame) – the moving element.

reference_coordinate_system (str (default: 'global')) – the coordinate system of the reference element that have been used to annotate the landmarks.

moving_coordinate_system (str (default: 'global')) – the coordinate system of the moving element that have been used to annotate the landmarks.

new_coordinate_system (Optional[str] (default: None)) – If provided, both elements will be mapped to this new coordinate system with the new transformations just computed.

write_to_sdata (Optional[SpatialData] (default: None)) – If provided, the transformations will be saved to disk in the specified SpatialData object. The SpatialData object must be backed and must contain both the reference and moving elements.

: A similarity transformation that maps the moving element to the same coordinate of reference element in the coordinate system specified by reference_coordinate_system.

: A similarity transformation that maps the moving element to the same coordinate of reference element in the coordinate system specified by reference_coordinate_system.

Remove (inplace) all transformations to a specific coordinate system from all the elements of a SpatialData object.

sdata (SpatialData) – The SpatialData object.

coordinate_system (str) – The coordinate system to remove the transformations from.

---

## 

**URL:** https://spatialdata.scverse.org/en/stable/_sources/api/datasets.md

---

## 

**URL:** https://spatialdata.scverse.org/en/stable/_sources/api/data_formats.md

---

## 

**URL:** https://spatialdata.scverse.org/en/stable/_sources/api/dataloader.md

---

## 

**URL:** https://spatialdata.scverse.org/en/stable/_sources/api.md

---

## Testing utilities — spatialdata

**URL:** https://spatialdata.scverse.org/en/stable/api/testing.html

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

---

## SpatialData object — spatialdata

**URL:** https://spatialdata.scverse.org/en/stable/api/SpatialData.html

**Contents:**
- SpatialData object
- Contents
- SpatialData object#

The SpatialData object.

The SpatialData object is a modular container for arbitrary combinations of SpatialElements and annotation tables. The elements can be accesses separately and are stored as standard types (anndata.AnnData, geopandas.GeoDataFrame, xarray.DataArray).

The elements need to pass a validation step. To construct valid elements you can use the parsers that we provide:

images (Optional[dict[str, DataArray | DataTree]] (default: None)) – Dict of 2D and 3D image elements. The following parsers are available: Image2DModel, Image3DModel.

labels (Optional[dict[str, DataArray | DataTree]] (default: None)) – Dict of 2D and 3D labels elements. Labels are regions, they can’t contain annotation, but they can be annotated by a table. The following parsers are available: Labels2DModel, Labels3DModel.

points (Optional[dict[str, DataFrame]] (default: None)) – Dict of points elements. Points can contain annotations. The following parsers is available: PointsModel.

shapes (Optional[dict[str, GeoDataFrame]] (default: None)) – Dict of 2D shapes elements (circles, polygons, multipolygons). Shapes are regions, they can’t contain annotation, but they can be annotated by a table. The following parsers are available: ShapesModel.

table – AnnData table containing annotations for regions (labels and shapes). The following parsers is available: TableModel.

The SpatialElements are stored with standard types:

images and labels are stored as xarray.DataArray or datatree.DataTree objects.

points are stored as dask.dataframe.DataFrame objects.

shapes are stored as geopandas.GeoDataFrame.

The table can annotate regions (shapesor labels) and can be used to store additional information. Points are not regions but 0-dimensional locations. They can’t be annotated by a table, but they can store annotation directly.

Deprecated. Use sdata[name] = image instead.

Deprecated. Use sdata[name] = labels instead.

Deprecated. Use sdata[name] = points instead.

Deprecated. Use sdata[name] = shapes instead.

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

Create a SpatialData object from a dict of elements.

elements_dict (dict[str, DataArray | DataTree | GeoDataFrame | DataFrame | AnnData]) – Dict of elements. The keys are the names of the elements and the values are the elements. A table can be present in the dict, but only at most one; its name is not used and can be anything.

attrs (Optional[Mapping[Any, Any]] (default: None)) – Additional attributes to store in the SpatialData object.

: The SpatialData object.

: The SpatialData object.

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

default_value (Union[DataArray, DataTree, GeoDataFrame, DataFrame, AnnData, None] (default: None)) – The default value (a SpatialElement or a table) to return if the key is not found. Default is None.

DataArray | DataTree | GeoDataFrame | DataFrame | AnnData | None

: The SpatialData element associated with the given key, if found. Otherwise, the default value is returned.

: The SpatialData element associated with the given key, if found. Otherwise, the default value is returned.

Get the regions annotated by a table.

table (AnnData) – The AnnData table for which to retrieve annotated regions.

: The annotated regions.

: The annotated regions.

Retrieve a specific key from sdata.attrs and return it in the specified format.

key (str) – The key to retrieve from the attrs.

return_as (Optional[Literal['dict', 'json', 'df']] (default: None)) – The format in which to return the data. Options are ‘dict’, ‘json’, ‘df’. If None, the function returns the data in its original format.

sep (str (default: '_')) – Separator for nested keys in flattened data. Defaults to “_”.

flatten (bool (default: True)) – If True, flatten the data if it is a mapping. Defaults to True.

dict[str, Any] | str | DataFrame

: The data associated with the specified key, returned in the specified format. The format can be a dictionary, JSON string, or Pandas DataFrame, depending on the value of return_as.

: The data associated with the specified key, returned in the specified format. The format can be a dictionary, JSON string, or Pandas DataFrame, depending on the value of return_as.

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

Create a SpatialData object from a dict of named elements and an optional table.

elements (dict[str, DataArray | DataTree | GeoDataFrame | DataFrame]) – A dict of named elements.

tables (Union[AnnData, dict[str, AnnData], None] (default: None)) – An optional table or dictionary of tables

attrs (Optional[Mapping[Any, Any]] (default: None)) – Additional attributes to store in the SpatialData object.

: The SpatialData object.

: The SpatialData object.

Check if the data is backed by a Zarr storage or if it is in-memory.

Check if an object is self-contained; self-contained objects have a simpler disk storage layout.

A SpatialData object is said to be self-contained if all its SpatialElements or AnnData tables are self-contained. A SpatialElement or AnnData table is said to be self-contained when it does not depend on a Dask computational graph (i.e. it is not “lazy”) or when it is Dask-backed and each file that is read in the Dask computational graph is contained within the Zarr store associated with the SpatialElement.

Currently, Points, Labels and Images are always represented lazily, while Shapes and Tables are always in-memory. Therefore, the latter are always self-contained.

Printing a SpatialData object will show if any of its elements are not self-contained.

element_name (Optional[str] (default: None)) – The name of the element to check. If None, the SpatialData object is checked instead.

: A boolean value indicating whether the SpatialData object is self-contained.

: A boolean value indicating whether the SpatialData object is self-contained.

Generally, it is preferred to work with self-contained SpatialData objects; working with non-self-contained SpatialData objects is possible but requires more care when performing IO operations:

Non-self-contained elements depend on files outside the Zarr store associated with the SpatialData object. Therefore, changes on these external files (such as deletion), will be reflected in the SpatialData object.

When calling write_element() and write_element() metadata, the changes will be applied to the Zarr store associated with the SpatialData object, not on the external files.

Locate a SpatialElement within the SpatialData object and returns its Zarr paths relative to the root.

element (DataArray | DataTree | GeoDataFrame | DataFrame) – The queried SpatialElement

: A list of Zarr paths of the element relative to the root (multiple copies of the same element are allowed). The list is empty if the element is not present.

: A list of Zarr paths of the element relative to the root (multiple copies of the same element are allowed). The list is empty if the element is not present.

Read a SpatialData object from a Zarr storage (on-disk or remote).

file_path (Path | str) – The path or URL to the Zarr storage.

selection (Optional[tuple[str]] (default: None)) – The elements to read (images, labels, points, shapes, table). If None, all elements are read.

: The SpatialData object.

: The SpatialData object.

Rename coordinate systems.

rename_dict (dict[str, str]) – A dictionary mapping old coordinate system names to new coordinate system names.

The method does not allow to rename a coordinate system into an existing one, unless the existing one is also renamed in the same call.

Set the channel names for a image SpatialElement in the SpatialData object.

This method assumes that the SpatialData object and the element are already stored on disk as it will also overwrite the channel names metadata on disk. In case either the SpatialData object or the element are not stored on disk, please use SpatialData.set_image_channel_names instead.

element_name (str) – Name of the image SpatialElement.

channel_names (str | list[str]) – The channel names to be assigned to the c dimension of the image SpatialElement.

write (bool (default: False)) – Whether to overwrite the channel metadata on disk.

Set the SpatialElement annotation target of a given AnnData table.

table_name (str) – The name of the table to set the annotation target for.

region (str | Series | list[str]) – The name of the target element for the annotation. This can either be a string or a pandas Series object.

region_key (Optional[str] (default: None)) – The region key for the annotation. If not specified, defaults to None which means the currently set region key is reused.

instance_key (Optional[str] (default: None)) – The instance key for the annotation. If not specified, defaults to None which means the currently set instance key is reused.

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

Update the annotation target of the table using the region_key column in table.obs.

The table must already contain annotation metadata, e.g. the region, region_key and instance_key must already be specified for the table. If this is not the case please use TableModel.parse instead and specify the annotation metadata by passing the correct arguments to that function.

table (AnnData) – The AnnData table for which to set the annotation target.

region_key (Optional[str] (default: None)) – The column in table.obs containing the rows specifying the SpatialElements being annotated. If None the current value for region_key in the annotation metadata of the table is used. If specified but different from the current region_key, the current region_key is overwritten.

: The table for which the annotation target has been set.

: The table for which the annotation target has been set.

Validate the presence of the annotation target of a SpatialData table in the SpatialData object.

This method validates a table in the SpatialData object to ensure that if annotation metadata is present, the annotation target (SpatialElement) is present in the SpatialData object, the dtypes of the instance key column in the table and the annotation target do not match. Otherwise, a warning is raised.

table (AnnData) – The table potentially annotating a SpatialElement

UserWarning – If the table is annotating elements not present in the SpatialData object.

UserWarning – The dtypes of the instance key column in the table and the annotation target do not match.

Write the SpatialData object to a Zarr store.

file_path (str | Path) – The path to the Zarr store to write to.

overwrite (bool (default: False)) – If True, overwrite the Zarr store if it already exists. If False, write() will fail if the Zarr store already exists.

consolidate_metadata (bool (default: True)) – If True, triggers zarr.convenience.consolidate_metadata(), which writes all the metadata in a single file at the root directory of the store. This makes the data cloud accessible, which is required for certain cloud stores (such as S3).

format (Union[SpatialDataFormat, list[SpatialDataFormat], None] (default: None)) – The format to use for writing the elements of the SpatialData object. It is recommended to leave this parameter equal to None (default to latest format for all the elements). If not None, it must be either a format for an element, or a list of formats. For example it can be a subset of the following list [RasterFormatVXX(), ShapesFormatVXX(), PointsFormatVXX(), TablesFormatVXX()]. (XX denote the version number, and should be replaced with the respective format; the version numbers can differ across elements). By default, the latest format is used for all elements, i.e. CurrentRasterFormat, CurrentShapesFormat, CurrentPointsFormat, CurrentTablesFormat.

Write channel names to disk for a single image element, or for all image elements, without rewriting the data.

element_name (Optional[str] (default: None)) – The name of the element to write the channel names of. If None, write the channel names of all image elements.

Write a single element, or a list of elements, to the Zarr store used for backing.

The element must already be present in the SpatialData object.

element_name (str | list[str]) – The name(s) of the element(s) to write.

overwrite (bool (default: False)) – If True, overwrite the element if it already exists.

format (Union[SpatialDataFormat, list[SpatialDataFormat], None] (default: None)) – It is recommended to leave this parameter equal to None. See more details in the documentation ofSpatialData.write().

If you pass a list of names, the elements will be written one by one. If an error occurs during the writing of an element, the writing of the remaining elements will not be attempted.

Write the metadata of a single element, or of all elements, to the Zarr store, without rewriting the data.

Currently only the transformations and the consolidated metadata can be re-written without re-writing the data.

Future versions of SpatialData will support writing the following metadata without requiring a rewrite of the data:

.uns[‘spatialdata_attrs’] metadata for AnnData;

.attrs[‘spatialdata_attrs’] metadata for DaskDataFrame;

OMERO metadata for the channel name of images.

element_name (Optional[str] (default: None)) – The name of the element to write. If None, write the metadata of all elements.

consolidate_metadata (Optional[bool] (default: None)) – If True, consolidate the metadata to more easily support remote reading. By default write the metadata only if the metadata was already consolidated.

When using the methods write() and write_element(), the metadata is written automatically.

Write transformations to disk for a single element, or for all elements, without rewriting the data.

element_name (Optional[str] (default: None)) – The name of the element to write. If None, write the transformations of all elements.

Dictionary of global attributes on this SpatialData object.

Operations on SpatialData objects such as subset(), query(), …, will pass the .attrs by reference. If you want to modify the .attrs without affecting the original object, you should either use copy.deepcopy(sdata.attrs) or eventually copy the SpatialData object using spatialdata.deepcopy().

Return images as a Dict of name to image data.

Return labels as a Dict of name to label data.

Path to the Zarr storage.

Return points as a Dict of name to point data.

An accessor to the query operations.

spatialdata.bounding_box_query, spatialdata.polygon_query

Return shapes as a Dict of name to shape data.

Return table with name table from tables if it exists.

Return tables dictionary.

dict[str, AnnData] Either the empty dictionary or a dictionary with as values the strings representing the table names and as values the AnnData tables themselves.

**Examples:**

Example 1 (unknown):
```unknown
>>> sdata.query.bounding_box_query(...)
>>> sdata.query.polygon_query(...)
```

---

## 

**URL:** https://spatialdata.scverse.org/en/stable/_sources/api/testing.md

---

## Input/Output — spatialdata

**URL:** https://spatialdata.scverse.org/en/stable/api/io.html

**Contents:**
- Input/Output
- Contents
- Input/Output#

To read the data from a specific technology (e.g., Xenium, MERSCOPE, …), you can use any of the spatialdata-io readers.

Read a SpatialData dataset from a zarr store (on-disk or remote).

store (str | Path | Group) – Path to the zarr store (on-disk or remote) or a zarr.Group object.

selection (Optional[tuple[str]] (default: None)) – List of elements to read from the zarr store (images, labels, points, shapes, table). If None, all elements are read.

on_bad_files (Literal[<BadFileHandleMethod.ERROR: 'error'>, <BadFileHandleMethod.WARN: 'warn'>] (default: <BadFileHandleMethod.ERROR: 'error'>)) – Specifies what to do upon encountering a bad file, e.g. corrupted, invalid or missing files. Allowed values are : ’error’, raise an exception when a bad file is encountered. Reading aborts immediately with an error. ’warn’, raise a warning when a bad file is encountered and skip that file. A SpatialData object is returned containing only elements that could be read. Failures can only be determined from the warnings.

Specifies what to do upon encountering a bad file, e.g. corrupted, invalid or missing files. Allowed values are :

’error’, raise an exception when a bad file is encountered. Reading aborts immediately with an error.

’warn’, raise a warning when a bad file is encountered and skip that file. A SpatialData object is returned containing only elements that could be read. Failures can only be determined from the warnings.

: A SpatialData object.

: A SpatialData object.

Save all the transformations of a SpatialData object to disk.

The SpatialData object

Get the backing files that appear in the Dask computational graph of an element/any element of a SpatialData object.

element (SpatialData | DataArray | DataTree | GeoDataFrame | DataFrame | AnnData) – The element to get the backing files from.

: List of backing files.

: List of backing files.

It is possible for lazy objects to be constructed from multiple files.

---

## 

**URL:** https://spatialdata.scverse.org/en/stable/_sources/references.md

---

## Data Loaders — spatialdata

**URL:** https://spatialdata.scverse.org/en/stable/api/dataloader.html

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

tile_dim_in_units (Optional[float] (default: None)) – The dimension of the requested tile in the units of the target coordinate system. This specifies the extent of the tile; this parameter is not related to the size in pixel of each returned tile. If tile_dim_in_units is passed, tile_scale is ignored.

rasterize (bool (default: False)) – If True, the images are rasterized using spatialdata.rasterize() into the target coordinate system; this applies the coordinate transformations to the data. If False, the images are queried using spatialdata.bounding_box_query() from the pixel coordinate system; this back-transforms the target tile into the pixel coordinates. If the back-transformed tile is not aligned with the pixel grid, the returned tile will correspond to the bounding box of the back-transformed tile (so that the returned tile is axis-aligned to the pixel grid).

return_annotations (Union[list[str], str, None] (default: None)) – If not None, one or more values from the table are returned together with the image tile in a tuple. Only columns in anndata.AnnData.obs and anndata.AnnData.X can be returned. If None, it will return a SpatialData object with the table consisting of the row that annotates the region from which the tile was extracted.

table_name (Optional[str] (default: None)) – The name of the table in the SpatialData object to be used for the annotations. Currently only a single table is supported. If you have multiple tables, you can concatenate them into a single table that annotates multiple regions.

transform (Optional[Callable[[Any], Any]] (default: None)) – A data transformations (for instance, a normalization operation; not to be confused with a coordinate transformation) to be applied to the image and the table value. It is a Callable, with Any as return type, that takes as input the (image, table_value) tuple (when return_annotations is not None) or a Callable that takes as input the SpatialData object (when return_annotations is None).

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

---

## 

**URL:** https://spatialdata.scverse.org/en/stable/_sources/api/SpatialData.md

---

## API — spatialdata

**URL:** https://spatialdata.scverse.org/en/stable/api.html

**Contents:**
- API
- API#

---
