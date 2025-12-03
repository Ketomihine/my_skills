# Cellchat-Pkg-Local-Fixed - Plotting Utilities

**Pages:** 4

---

## Generate colors from a customed color palette

**URL:** http://127.0.0.1:9160/man_html/scPalette.html

**Contents:**
- Generate colors from a customed color palette
  - Description
  - Usage
  - Arguments
  - Value

Generate colors from a customed color palette

A color palette for plotting

**Examples:**

Example 1 (unknown):
```unknown
scPalette(n)
```

Example 2 (R):
```R
scPalette(n)
```

---

## Color interpolation

**URL:** http://127.0.0.1:9160/man_html/colorRamp3.html

**Contents:**
- Color interpolation
  - Description
  - Usage
  - Arguments
  - Value
  - Examples

This function is modified from https://rdrr.io/cran/circlize/src/R/utils.R Colors are linearly interpolated according to break values and corresponding colors through CIE Lab color space ('colorspace::LAB') by default. Values exceeding breaks will be assigned with corresponding maximum or minimum colors.

A vector indicating numeric breaks

A vector of colors which correspond to values in “breaks“

A single value in “[0, 1]“. 0 refers to no transparency and 1 refers to full transparency

color space in which colors are interpolated. Value should be one of "RGB", "HSV", "HLS", "LAB", "XYZ", "sRGB", "LUV", see 'colorspace::color-class' for detail.

It returns a function which accepts a vector of numeric values and returns interpolated colors.

**Examples:**

Example 1 (unknown):
```unknown
colorRamp3(breaks, colors, transparency = 0, space = "LAB")
```

Example 2 (R):
```R
colorRamp3(breaks, colors, transparency = 0, space = "LAB")
```

Example 3 (unknown):
```unknown
transparency
```

Example 4 (unknown):
```unknown
## Not run: 
col_fun = colorRamp3(c(-1, 0, 1), c("green", "white", "red"))
col_fun(c(-2, -1, -0.5, 0, 0.5, 1, 2))

## End(Not run)
```

Example 5 (R):
```R
## Not run: 
col_fun = colorRamp3(c(-1, 0, 1), c("green", "white", "red"))
col_fun(c(-2, -1, -0.5, 0, 0.5, 1, 2))

## End(Not run)
```

---

## Generate ggplot2 colors

**URL:** http://127.0.0.1:9160/man_html/ggPalette.html

**Contents:**
- Generate ggplot2 colors
  - Description
  - Usage
  - Arguments

Generate ggplot2 colors

number of colors to generate

**Examples:**

Example 1 (unknown):
```unknown
ggPalette(n)
```

Example 2 (R):
```R
ggPalette(n)
```

---

## modified vlnplot

**URL:** http://127.0.0.1:9160/man_html/modify_vlnplot.html

**Contents:**
- modified vlnplot
  - Description
  - Usage
  - Arguments

Features to plot (gene expression, metrics)

Which classes to include in the plot (default is all)

Name of a metadata column to split plot by;

defining the color for each cell group

whther show y-axis text

line width in the violin plot

adjust the white space between each plot

pass any arguments to VlnPlot in Seurat

**Examples:**

Example 1 (unknown):
```unknown
modify_vlnplot(
  object,
  features,
  idents = NULL,
  split.by = NULL,
  cols = NULL,
  show.text.y = TRUE,
  line.size = NULL,
  pt.size = 0,
  plot.margin = margin(0, 0, 0, 0, "cm"),
  ...
)
```

Example 2 (R):
```R
modify_vlnplot(
  object,
  features,
  idents = NULL,
  split.by = NULL,
  cols = NULL,
  show.text.y = TRUE,
  line.size = NULL,
  pt.size = 0,
  plot.margin = margin(0, 0, 0, 0, "cm"),
  ...
)
```

Example 3 (unknown):
```unknown
show.text.y
```

Example 4 (unknown):
```unknown
plot.margin
```

---
