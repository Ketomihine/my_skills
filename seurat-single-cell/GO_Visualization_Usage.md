# GO富集分析可视化使用指南

## 🎯 概述

本skill包含两种GO富集分析可视化方案：
- **分开版本**：每个GO类别（BP、CC、MF）独立成图
- **合并版本**：三个类别合并在一张图中，支持氧化应激优先选择

## 📋 环境要求

### 分开版本
```bash
# 任何标准R环境都可以
# 需要基础包：ggplot2, dplyr
```

### 合并版本 - 推荐使用完整功能
```bash
# 激活包含gground和ggprism的环境
source ~/miniconda3/etc/profile.d/conda.sh
conda activate r_gground

# 或者任何安装了以下包的环境：
# - gground (提供圆角图形)
# - ggprism (提供专业主题)
# - tidyverse
```

## 🚀 快速使用

### 1. 分开版本（适用于任何R环境）

```r
# 加载函数
source("/Users/zhy/.claude/skills/seurat-single-cell/go_visualization_separate.R")

# 准备数据（必须包含这些列名）
bp_data <- data.frame(
  Description = c("GO term 1", "GO term 2"),
  p.adjust = c(0.001, 0.002),
  Count = c(25, 18),
  ONTOLOGY = "BP"
)

cc_data <- data.frame(...)  # 同样格式，ONTOLOGY = "CC"
mf_data <- data.frame(...)  # 同样格式，ONTOLOGY = "MF"

# 创建可视化
plots <- create_all_separate_go_plots(
  bp_data = bp_data,
  cc_data = cc_data,
  mf_data = mf_data,
  output_dir = "separate_plots",
  filename_prefix = "MyAnalysis"
)

# 结果：
# - MyAnalysis_BP_enrichment.svg/png/pdf
# - MyAnalysis_CC_enrichment.svg/png/pdf
# - MyAnalysis_MF_enrichment.svg/png/pdf
```

### 2. 合并版本（推荐使用r_gground环境）

```bash
# 激活环境以获得完整功能
source ~/miniconda3/etc/profile.d/conda.sh
conda activate r_gground
```

```r
# 加载函数
source("/Users/zhy/.claude/skills/seurat-single-cell/go_visualization_combined.R")

# 准备数据（三个类别合并的数据框）
combined_data <- rbind(bp_data, cc_data, mf_data)

# 创建可视化
plot <- create_combined_go_plot(
  go_data = combined_data,
  output_dir = "combined_plots",
  filename_prefix = "MyAnalysis"
)

# 结果：
# - MyAnalysis_Visualization.svg/png/pdf
# 包含所有三个类别在一图中，氧化应激terms优先显示
```

## 📊 数据格式要求

两个函数都需要数据框包含以下**确切列名**：

| 列名 | 类型 | 描述 |
|------|------|------|
| `Description` | 字符 | GO term描述 |
| `p.adjust` | 数值 | 校正后p值 |
| `Count` | 整数 | 基因数量 |
| `ONTOLOGY` | 字符 | 类别："BP"、"CC"或"MF" |

## 🎨 特性对比

| 特性 | 分开版本 | 合并版本 |
|------|----------|----------|
| **环境要求** | 任何R环境 | r_gground环境（推荐） |
| **图形样式** | 标准ggplot2 | 圆角+专业主题 |
| **空间效率** | 3个独立文件 | 1个综合文件 |
| **氧化应激优先** | ❌ | ✅ |
| **类别分组** | ❌ | ✅ |
| **自动排序** | ✅ p值从小到大 | ✅ p值从小到大 |

## 🔧 与Seurat工作流集成

```r
# 完整示例：从Seurat到发表级图表
library(Seurat)
library(clusterProfiler)

# 1. 获取marker基因
markers <- FindAllMarkers(seurat_obj, only.pos = TRUE)

# 2. GO富集分析（以cluster 0为例）
cluster0_markers <- subset(markers, cluster == 0 & p_val_adj < 0.05)
gene_list <- cluster0_markers$avg_log2FC
names(gene_list) <- cluster0_markers$gene

# 3. 转换为ENTREZ ID并运行富集分析
library(org.Hs.eg.db)
entrez_ids <- bitr(names(gene_list), fromType = "SYMBOL",
                   toType = "ENTREZID", OrgDb = org.Hs.eg.db)

ego_bp <- enrichGO(gene = entrez_ids$ENTREZID, OrgDb = org.Hs.eg.db,
                   ont = "BP", pAdjustMethod = "BH")
ego_cc <- enrichGO(gene = entrez_ids$ENTREZID, OrgDb = org.Hs.eg.db,
                   ont = "CC", pAdjustMethod = "BH")
ego_mf <- enrichGO(gene = entrez_ids$ENTREZID, OrgDb = org.Hs.eg.db,
                   ont = "MF", pAdjustMethod = "BH")

# 4. 转换为可读格式
ego_bp <- setReadable(ego_bp, OrgDb = org.Hs.eg.db, keyType = "ENTREZID")
ego_cc <- setReadable(ego_cc, OrgDb = org.Hs.eg.db, keyType = "ENTREZID")
ego_mf <- setReadable(ego_mf, OrgDb = org.Hs.eg.db, keyType = "ENTREZID")

# 5. 准备数据
bp_data <- data.frame(Description = ego_bp$Description,
                      p.adjust = ego_bp$p.adjust,
                      Count = ego_bp$Count, ONTOLOGY = "BP")
cc_data <- data.frame(Description = ego_cc$Description,
                      p.adjust = ego_cc$p.adjust,
                      Count = ego_cc$Count, ONTOLOGY = "CC")
mf_data <- data.frame(Description = ego_mf$Description,
                      p.adjust = ego_mf$Adjust,
                      Count = ego_mf$Count, ONTOLOGY = "MF")

# 6. 创建可视化
source("/Users/zhy/.claude/skills/seurat-single-cell/go_visualization_separate.R")
source("/Users/zhy/.claude/skills/seurat-single-cell/go_visualization_combined.R")

# 分开版本
separate_plots <- create_all_separate_go_plots(
  bp_data, cc_data, mf_data,
  output_dir = "cluster0_separate",
  filename_prefix = "Cluster0"
)

# 合并版本（推荐用r_gground环境）
combined_plot <- create_combined_go_plot(
  rbind(bp_data, cc_data, mf_data),
  output_dir = "cluster0_combined",
  filename_prefix = "Cluster0"
)

# 7. 结果可直接用于发表！
```

## ⚠️ 重要注意事项

1. **列名必须完全匹配**：`Description`, `p.adjust`, `Count`, `ONTOLOGY`
2. **ONTOLOGY值必须大写**：`"BP"`, `"CC"`, `"MF"`
3. **p.adjust必须是数值型**，不是字符串
4. **合并版本会自动选择氧化应激相关terms优先显示**
5. **两个版本都按p值排序，最显著在顶部**

## 🔍 故障排除

### 环境相关问题
```r
# 检查当前环境
cat("当前conda环境:", Sys.getenv("CONDA_DEFAULT_ENV"), "\n")

# 检查包可用性
cat("gground可用:", requireNamespace("gground", quietly = TRUE), "\n")
cat("ggprism可用:", requireNamespace("ggprism", quietly = TRUE), "\n")
```

### 数据格式问题
```r
# 检查数据格式
str(bp_data)  # 应该显示正确的列名和数据类型
summary(bp_data)  # 检查数值范围
```

## 📞 技术支持

- 分开版本：适用于任何标准R环境，无特殊依赖
- 合并版本：推荐使用 `r_gground` conda环境获得完整功能
- 函数会自动检测环境并适配可用的功能