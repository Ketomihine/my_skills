# ==============================================================================
# 完整对比测试 - 分开版本 + 合并版本 与原始脚本对比
# ==============================================================================

cat("=== 开始完整对比测试（分开+合并版本）===\n")

# 加载必要的包
suppressPackageStartupMessages({
  library(ggplot2)
  library(dplyr)
  library(tibble)
  library(stringr)
})

# 创建相同的测试数据
set.seed(123)

# 测试数据
bp_test_data <- data.frame(
  Description = c(
    "oxidative stress response",
    "reactive oxygen species metabolic process",
    "cellular response to oxidative stress",
    "antioxidant activity",
    "regulation of reactive oxygen species metabolic process"
  ),
  p.adjust = c(0.001, 0.002, 0.003, 0.005, 0.008),
  Count = c(25, 18, 22, 15, 12),
  ONTOLOGY = "BP"
)

cc_test_data <- data.frame(
  Description = c(
    "mitochondrial matrix",
    "mitochondrial inner membrane",
    "cytosol",
    "peroxisome",
    "extracellular space"
  ),
  p.adjust = c(0.0015, 0.0035, 0.006, 0.009, 0.013),
  Count = c(20, 16, 12, 8, 15),
  ONTOLOGY = "CC"
)

mf_test_data <- data.frame(
  Description = c(
    "oxidoreductase activity",
    "antioxidant activity",
    "peroxidase activity",
    "catalase activity",
    "superoxide dismutase activity"
  ),
  p.adjust = c(0.002, 0.004, 0.007, 0.011, 0.016),
  Count = c(30, 12, 8, 6, 5),
  ONTOLOGY = "MF"
)

cat("✓ 测试数据创建完成\n")

# ==============================================================================
# 1. 分开版本对比测试
# ==============================================================================

cat("\n=== 1. 分开版本对比测试 ===\n")

# 加载skill分开版本函数
source("go_visualization_separate.R")

# 创建skill分开版本输出目录
skill_separate_dir <- "~/Desktop/complete_comparison_test/Skill_Separate"
dir.create(skill_separate_dir, recursive = TRUE, showWarnings = FALSE)

# 使用skill分开版本
skill_separate_plots <- create_all_separate_go_plots(
  bp_data = bp_test_data,
  cc_data = cc_test_data,
  mf_data = mf_test_data,
  output_dir = skill_separate_dir,
  filename_prefix = "Skill",
  width = 11,
  height = 8
)

# 创建原始分开版本（完全复制原始函数）
create_go_plot_original <- function(data, ontology_name, fill_color = "#74c476",
                                   width = 11, height = 8) {

  plot_data <- data %>%
    arrange(p.adjust) %>%
    mutate(Description = factor(Description, levels = rev(unique(Description))),
           ONTOLOGY = ontology_name)

  p <- plot_data %>%
    ggplot() +
    geom_bar(aes(x = -log10(p.adjust), y = Description, fill = ONTOLOGY),
             stat = "identity", width = 0.7) +
    geom_text(aes(x = 0.1, y = Description, label = Description),
              hjust = "left", size = 3.9) +
    geom_point(aes(x = max(-log10(p.adjust)) + 1.5, y = Description,
                   size = Count, fill = ONTOLOGY),
               shape = 21, color = "white", stroke = 1) +
    geom_text(aes(x = max(-log10(p.adjust)) + 1.5, y = Description,
                  label = Count),
              size = 3.5, color = "black") +

    scale_x_continuous(expand = expansion(mult = c(0, 0.25))) +
    scale_fill_manual(values = setNames(fill_color, ontology_name),
                     name = "ONTOLOGY",
                     guide = guide_legend(
                       override.aes = list(shape = 22, size = 4),
                       title.position = "top",
                       keywidth = unit(0.8, "cm"),
                       keyheight = unit(0.8, "cm")
                     )) +
    scale_size(range = c(5, 8.5),
               name = "Count",
               guide = guide_legend(
                 override.aes = list(fill = "black", color = "black", shape = 21),
                 title.position = "top",
                 keywidth = unit(0.8, "cm"),
                 keyheight = unit(0.8, "cm")
               )) +

    labs(x = "-log10(p.adjust)", y = "Description") +

    theme_bw() +
    theme(
      panel.grid = element_blank(),
      legend.position = "right",
      legend.justification = "top",
      legend.box = "vertical",
      legend.box.spacing = unit(0.5, "cm"),
      legend.title = element_text(size = 12, face = "bold"),
      legend.text = element_text(size = 10),
      legend.background = element_rect(fill = "white", color = "black", linewidth = 0.5),
      legend.margin = margin(10, 10, 10, 10),
      panel.border = element_rect(linewidth = 1),
      plot.margin = margin(t = 1, r = 1, b = 1, l = 1, unit = "cm"),
      axis.text = element_text(color = "#000000", size = 14),
      axis.text.y.left = element_blank(),
      axis.ticks.length.y.left = unit(10, "pt"),
      axis.ticks.y.left = element_line(color = NA),
      axis.title = element_text(color = "#000000", size = 15),
      panel.background = element_blank()
    )

  return(p)
}

# 创建原始分开版本输出目录
original_separate_dir <- "~/Desktop/complete_comparison_test/Original_Separate"
dir.create(original_separate_dir, recursive = TRUE, showWarnings = FALSE)

# 生成原始分开版本
p_bp_original <- create_go_plot_original(bp_test_data, "GO_BP", fill_color = "#74c476")
p_cc_original <- create_go_plot_original(cc_test_data, "GO_CC", fill_color = "#f46d43")
p_mf_original <- create_go_plot_original(mf_test_data, "GO_MF", fill_color = "#41b6c4")

ggsave(file.path(original_separate_dir, "GO_BP_enrichment.png"), plot = p_bp_original, width = 11, height = 8, dpi = 300)
ggsave(file.path(original_separate_dir, "GO_CC_enrichment.png"), plot = p_cc_original, width = 11, height = 8, dpi = 300)
ggsave(file.path(original_separate_dir, "GO_MF_enrichment.png"), plot = p_mf_original, width = 11, height = 8, dpi = 300)

cat("✓ 分开版本对比完成\n")

# ==============================================================================
# 2. 合并版本对比测试
# ==============================================================================

cat("\n=== 2. 合并版本对比测试 ===\n")

# 加载skill合并版本函数
source("go_visualization_combined.R")

# 创建skill合并版本输出目录
skill_combined_dir <- "~/Desktop/complete_comparison_test/Skill_Combined"
dir.create(skill_combined_dir, recursive = TRUE, showWarnings = FALSE)

# 使用skill合并版本
combined_data <- rbind(bp_test_data, cc_test_data, mf_test_data)
skill_combined_plot <- create_combined_go_plot(
  go_data = combined_data,
  output_dir = skill_combined_dir,
  filename_prefix = "Skill"
)

# 创建原始合并版本（完全复制原始函数）
plot_go_enrichment_original <- function(use_pathway) {

  use_pathway <- use_pathway %>%
    mutate(ONTOLOGY = factor(ONTOLOGY, levels = rev(c('BP', 'CC', 'MF')))) %>%
    arrange(ONTOLOGY, p.adjust) %>%
    mutate(Description = factor(Description, levels = rev(unique(Description)))) %>%
    tibble::rowid_to_column('index')

  width <- 0.5
  xaxis_max <- max(-log10(use_pathway$p.adjust)) + 1

  rect.data <- use_pathway %>%
    group_by(ONTOLOGY) %>%
    summarize(n = n()) %>%
    ungroup() %>%
    mutate(
      xmin = -3 * width,
      xmax = -2 * width,
      ymax = cumsum(n),
      ymin = lag(ymax, default = 0) + 0.6,
      ymax = ymax + 0.4
    )

  pal <- c('#7bc4e2', '#acd372', '#fbb05b')
  names(pal) <- c('BP', 'CC', 'MF')

  p <- use_pathway %>%
    ggplot(aes(-log10(p.adjust), y = index, fill = ONTOLOGY)) +
    geom_round_col(
      aes(y = Description), width = 0.6, alpha = 0.8
    ) +
    geom_text(
      aes(x = 0.05, label = Description),
      hjust = 0, size = 4
    ) +
    geom_point(
      aes(x = -width, size = Count),
      shape = 21
    ) +
    geom_text(
      aes(x = -width, label = Count),
      size = 3
    ) +
    scale_size_continuous(name = 'Count', range = c(5, 12)) +
    geom_round_rect(
      aes(xmin = xmin, xmax = xmax, ymin = ymin, ymax = ymax,
          fill = ONTOLOGY),
      data = rect.data,
      radius = unit(2, 'mm'),
      inherit.aes = FALSE
    ) +
    geom_text(
      aes(x = (xmin + xmax) / 2, y = (ymin + ymax) / 2, label = ONTOLOGY),
      data = rect.data,
      inherit.aes = FALSE,
      size = 4, fontface = 'plain'
    ) +
    geom_segment(
      aes(x = 0, y = 0, xend = xaxis_max, yend = 0),
      linewidth = 0.5,
      inherit.aes = FALSE
    ) +
    labs(
      y = NULL,
      x = "-log10(p.adjust)"
    ) +
    scale_fill_manual(name = 'Category', values = pal) +
    scale_colour_manual(values = pal) +
    scale_x_continuous(
      breaks = seq(0, xaxis_max, 2),
      expand = expansion(c(0, 0))
    ) +
    theme_prism() +
    theme(
      axis.text.y = element_blank(),
      axis.line = element_blank(),
      axis.ticks.y = element_blank(),
      legend.title = element_text(face = "plain"),
      axis.title.x = element_text(face = "plain"),
      axis.text.x = element_text(face = "plain"),
      legend.text = element_text(face = "plain"),
      axis.ticks.x = element_line(linewidth = 0.5)
    )

  return(p)
}

# 原始合并版本的数据处理流程
select_terms_original <- function(go_data, limit = 5) {
  keyword_pattern <- "(oxid|reactive oxygen|antioxid)"
  selections <- list()

  for(ontology in c("BP", "CC", "MF")) {
    ontology_data <- go_data[go_data$ONTOLOGY == ontology, ]

    if(nrow(ontology_data) == 0) {
      selections[[ontology]] <- character()
      next
    }

    ontology_data$desc_lower <- tolower(ontology_data$Description)

    oxidative_terms <- ontology_data[stringr::str_detect(
      ontology_data$desc_lower, keyword_pattern), ]
    oxidative_terms <- oxidative_terms[order(oxidative_terms$p.adjust), ]

    selected <- oxidative_terms

    if(nrow(selected) < limit) {
      remaining <- ontology_data[
        !(ontology_data$Description %in% selected$Description), ]
      remaining <- remaining[order(remaining$p.adjust), ]

      if(nrow(remaining) > 0) {
        selected <- rbind(selected, head(remaining, limit - nrow(selected)))
      }
    }

    if(nrow(selected) > limit) {
      selected <- head(selected, limit)
    }

    selections[[ontology]] <- selected$Description
  }

  return(selections)
}

# 使用原始流程处理数据
my_selected_terms_original <- select_terms_original(combined_data, limit = 5)

filtered_data_original <- data.frame()
for(ontology in c("BP", "CC", "MF")) {
  ontology_data <- combined_data[combined_data$ONTOLOGY == ontology, ]
  terms_to_select <- my_selected_terms_original[[ontology]]

  if(length(terms_to_select) > 0) {
    selected_data <- ontology_data[ontology_data$Description %in% terms_to_select, ]

    if(nrow(selected_data) > 0) {
      selected_data <- selected_data[order(selected_data$p.adjust), ]
      filtered_data_original <- rbind(filtered_data_original, selected_data)
    }
  }
}

# 创建原始合并版本输出目录
original_combined_dir <- "~/Desktop/complete_comparison_test/Original_Combined"
dir.create(original_combined_dir, recursive = TRUE, showWarnings = FALSE)

# 生成原始合并版本
original_combined_plot <- plot_go_enrichment_original(filtered_data_original)
ggsave(file.path(original_combined_dir, "Proteome_GO_Visualization.png"),
       plot = original_combined_plot, width = 12, height = 10, dpi = 300)

cat("✓ 合并版本对比完成\n")

# ==============================================================================
# 3. 验证对比结果
# ==============================================================================

cat("\n=== 3. 验证对比结果 ===\n")

# 检查分开版本文件大小
cat("\n分开版本文件大小对比:\n")
separate_files <- c("GO_BP_enrichment.png", "GO_CC_enrichment.png", "GO_MF_enrichment.png")
for(file in separate_files) {
  orig_size <- file.info(file.path(original_separate_dir, file))$size
  skill_size <- file.info(file.path(skill_separate_dir, paste0("Skill_", file)))$size

  cat(sprintf("%-25s: %8d bytes\n", paste0("Original_", file), orig_size))
  cat(sprintf("%-25s: %8d bytes", paste0("Skill_", file), skill_size))

  if(orig_size == skill_size) {
    cat(" ✅ 相同\n")
  } else {
    diff_pct <- round(abs(skill_size - orig_size) / orig_size * 100, 1)
    cat(sprintf(" ❌ 不同 (%.1f%% 差异)\n", diff_pct))
  }
}

# 检查合并版本文件大小
cat("\n合并版本文件大小对比:\n")
orig_combined_size <- file.info(file.path(original_combined_dir, "Proteome_GO_Visualization.png"))$size
skill_combined_size <- file.info(file.path(skill_combined_dir, "Skill_Visualization.png"))$size

cat(sprintf("%-25s: %8d bytes\n", "Original_Combined", orig_combined_size))
cat(sprintf("%-25s: %8d bytes", "Skill_Combined", skill_combined_size))

if(orig_combined_size == skill_combined_size) {
  cat(" ✅ 相同\n")
} else {
  diff_pct <- round(abs(skill_combined_size - orig_combined_size) / orig_combined_size * 100, 1)
  cat(sprintf(" ❌ 不同 (%.1f%% 差异)\n", diff_pct))
}

cat("\n✓✓✓ 完整对比测试完成！✓✓✓\n")
cat("请检查桌面 ~/Desktop/complete_comparison_test/ 文件夹\n")
cat("包含4个子目录：Original_Separate, Skill_Separate, Original_Combined, Skill_Combined\n")