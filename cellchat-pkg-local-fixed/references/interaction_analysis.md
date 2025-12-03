# Cellchat-Pkg-Local-Fixed - Interaction Analysis

**Pages:** 2

---

## Comparing the number of inferred communication links between different datasets

**URL:** http://127.0.0.1:9160/man_html/compareInteractions.html

**Contents:**
- Comparing the number of inferred communication links between different datasets
  - Description
  - Usage
  - Arguments
  - Value

Comparing the number of inferred communication links between different datasets

A merged CellChat object

"count" or "weight". "count": comparing the number of interactions; "weight": comparing the total interaction weights (strength)

defining the color for each group of datasets

a vector giving the groups of different datasets to define colors of the bar plot. Default: only one group and a single color

the factor level in the defined group

Name of one metadata column defining faceting groups

the factor level in the defined group.facet

Number of rows in facet_grid()

main title of the plot

integer indicating the number of decimal places (round) to be used when 'measure' is 'weight'.

whether show the legend

adjusting parameters if rotating xtick.labels when x.lab.rot = TRUE

font size of the text

**Examples:**

Example 1 (unknown):
```unknown
compareInteractions(
  object,
  measure = c("count", "weight"),
  color.use = NULL,
  group = NULL,
  group.levels = NULL,
  group.facet = NULL,
  group.facet.levels = NULL,
  n.row = 1,
  color.alpha = 1,
  legend.title = NULL,
  width = 0.6,
  title.name = NULL,
  digits = 3,
  xlabel = NULL,
  ylabel = NULL,
  remove.xtick = FALSE,
  show.legend = TRUE,
  x.lab.rot = FALSE,
  angle.x = 45,
  vjust.x = NULL,
  hjust.x = 1,
  size.text = 10
)
```

Example 2 (R):
```R
compareInteractions(
  object,
  measure = c("count", "weight"),
  color.use = NULL,
  group = NULL,
  group.levels = NULL,
  group.facet = NULL,
  group.facet.levels = NULL,
  n.row = 1,
  color.alpha = 1,
  legend.title = NULL,
  width = 0.6,
  title.name = NULL,
  digits = 3,
  xlabel = NULL,
  ylabel = NULL,
  remove.xtick = FALSE,
  show.legend = TRUE,
  x.lab.rot = FALSE,
  angle.x = 45,
  vjust.x = NULL,
  hjust.x = 1,
  size.text = 10
)
```

Example 3 (unknown):
```unknown
group.levels
```

Example 4 (unknown):
```unknown
group.facet
```

Example 5 (unknown):
```unknown
group.facet.levels
```

Example 6 (unknown):
```unknown
color.alpha
```

Example 7 (unknown):
```unknown
legend.title
```

Example 8 (unknown):
```unknown
remove.xtick
```

Example 9 (unknown):
```unknown
show.legend
```

---

## Compute the number of interactions/interaction strength between cell types based on their associated cell subpopulations

**URL:** http://127.0.0.1:9160/man_html/mergeInteractions.html

**Contents:**
- Compute the number of interactions/interaction strength between cell types based on their associated cell subpopulations
  - Description
  - Usage
  - Arguments
  - Value

Compute the number of interactions/interaction strength between cell types based on their associated cell subpopulations

a factor defining the group for merging different clusters/subpopulations

An updated slot 'net' by adding three elements:

'count.merged': the number of interactions between cell types (i.e., merged cell groups)

'weight.merged': interaction strength between cell types (i.e., merged cell groups)

'group.merged' the defined group for merging different clusters/subpopulations

**Examples:**

Example 1 (unknown):
```unknown
mergeInteractions(object, group.merged)
```

Example 2 (R):
```R
mergeInteractions(object, group.merged)
```

Example 3 (unknown):
```unknown
group.merged
```

---
