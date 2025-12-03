# Cellchat-Pkg-Local-Fixed - Spatial Functions

**Pages:** 2

---

## Compute the region distance based on the spatial locations of each splot/cell of the spatial transcriptomics

**URL:** http://127.0.0.1:9160/man_html/computeRegionDistance.html

**Contents:**
- Compute the region distance based on the spatial locations of each splot/cell of the spatial transcriptomics
  - Description
  - Usage
  - Arguments
  - Value

Compute the region distance based on the spatial locations of each splot/cell of the spatial transcriptomics

a data matrix in which each row gives the spatial locations/coordinates of each cell/spot

a data frame including at least two columns named 'group' and 'samples'. 'meta$group' is a factor vector defining the regions/labels of each cell/spot. 'meta$samples' is a factor vector defining the sample labels of each dataset.

The maximum interaction/diffusion range of ligands. This hard threshold is used to filter out the connections between spatially distant regions

a numerical vector giving the conversion factor when converting spatial coordinates from Pixels or other units to Micrometers (i.e.,Microns).

For example, setting 'ratio = 0.18' indicates that 1 pixel equals 0.18um in the coordinates. For 10X visium, it is the ratio of the theoretical spot size (i.e., 65um) over the number of pixels that span the diameter of a theoretical spot size in the full-resolution image (i.e., 'spot.size.fullres' in the 'scalefactors_json.json' file).

a numerical vector giving the tolerance factor to increase the robustness when comparing the center-to-center distance against the 'interaction.range'. This can be the half value of cell/spot size in the unit of um.

For example, for 10X visium, 'tol' can be set as '65/2'; for slide-seq, 'tol' can be set as '10/2'. If the cell/spot size is not known, we provide a function 'computeCellDistance' to compute the center-to-center distance. 'tol' can be the the half value of the minimum center-to-center distance.

the minimum number of interacting cell pairs required for defining adjacent cell groups

Whether determining spatially proximal cell groups based on either the contact.range or the k-nearest neighbors (knn). By default 'contact.dependent = TRUE' when inferring contact-dependent and juxtacrine signaling (including ECM-Receptor and Cell-Cell Contact signaling classified in CellChatDB$interaction$annotation). If only focusing on 'Secreted Signaling', the 'contact.dependent' will be automatically set as FALSE except for 'contact.dependent.forced = TRUE'.

The interaction range (Unit: microns) to restrict the contact-dependent signaling. For spatial transcriptomics in a single-cell resolution, 'contact.range' is approximately equal to the estimated cell diameter (i.e., the cell center-to-center distance), which means that contact-dependent and juxtacrine signaling can only happens when the two cells are contact to each other.

Typically, 'contact.range = 10', which is a typical human cell size. However, for low-resolution spatial data such as 10X visium, it should be the cell center-to-center distance (i.e., 'contact.range = 100' for visium data). The function 'computeCellDistance' can compute the center-to-center distance.

Number of neighbors to restrict the contact-dependent signaling within the neatest neighbors. By default, CellChat uses 'contact.range' to restrict the contact-dependent signaling; however, users can also provide a value of 'contact.knn.k', in order to determine spatially proximal cell groups based on the k-nearest neighbors (knn). For 10X visium, contact.knn.k = 6. For other spatial technologies, this value may be hard to determine because the sequenced cells/spots are usually not regularly arranged.

Whether converting the adjacent matrix into symmetric one when determining spatially proximal cell groups. Default is TRUE, indicating that if adj(i,j) or adj(j,i) is zero, then both are zeros.

A list including a square matrix giving the pairwise region distances and an adjacent matrix indicating physically contacting cell groups based on either the contact.range or the k-nearest neighbors

**Examples:**

Example 1 (unknown):
```unknown
computeRegionDistance(
  coordinates,
  meta,
  interaction.range = NULL,
  ratio = NULL,
  tol = NULL,
  k.min = 10,
  contact.dependent = TRUE,
  contact.range = NULL,
  contact.knn.k = NULL,
  do.symmetric = TRUE
)
```

Example 2 (R):
```R
computeRegionDistance(
  coordinates,
  meta,
  interaction.range = NULL,
  ratio = NULL,
  tol = NULL,
  k.min = 10,
  contact.dependent = TRUE,
  contact.range = NULL,
  contact.knn.k = NULL,
  do.symmetric = TRUE
)
```

Example 3 (unknown):
```unknown
coordinates
```

Example 4 (unknown):
```unknown
interaction.range
```

Example 5 (unknown):
```unknown
contact.dependent
```

Example 6 (unknown):
```unknown
contact.range
```

Example 7 (unknown):
```unknown
contact.knn.k
```

Example 8 (unknown):
```unknown
do.symmetric
```

---

## Compute cell-cell distance based on the spatial coordinates

**URL:** http://127.0.0.1:9160/man_html/computeCellDistance.html

**Contents:**
- Compute cell-cell distance based on the spatial coordinates
  - Description
  - Usage
  - Arguments
  - Value

Compute cell-cell distance based on the spatial coordinates

a data matrix in which each row gives the spatial locations/coordinates of each cell/spot

The maximum interaction/diffusion range of ligands. This hard threshold is used to filter out the connections between spatially distant cells

The conversion factor when converting spatial coordinates from Pixels or other units to Micrometers (i.e.,Microns).

For example, setting 'ratio = 0.18' indicates that 1 pixel equals 0.18um in the coordinates. For 10X visium, it is the ratio of the theoretical spot size (i.e., 65um) over the number of pixels that span the diameter of a theoretical spot size in the full-resolution image (i.e., 'spot.size.fullres' in the 'scalefactors_json.json' file).

The tolerance factor to increase the robustness when comparing the center-to-center distance against the 'interaction.range'. This can be the half value of cell/spot size in the unit of um.

For example, for 10X visium, 'tol' can be set as '65/2'; for slide-seq, 'tol' can be set as '10/2'. If the cell/spot size is not known, we provide a function 'computeCellDistance' to compute the center-to-center distance. 'tol' can be the the half value of the minimum center-to-center distance.

an object of class "dist" giving the pairwise cell-cell distance

**Examples:**

Example 1 (unknown):
```unknown
computeCellDistance(
  coordinates,
  interaction.range = NULL,
  ratio = NULL,
  tol = NULL
)
```

Example 2 (R):
```R
computeCellDistance(
  coordinates,
  interaction.range = NULL,
  ratio = NULL,
  tol = NULL
)
```

Example 3 (unknown):
```unknown
coordinates
```

Example 4 (unknown):
```unknown
interaction.range
```

---
