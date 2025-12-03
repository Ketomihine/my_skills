# ==============================================================================
# 专门测试term和count颜色对齐问题
# ==============================================================================

cat("=== 测试term和count颜色对齐问题 ===\n")

# 加载必要的包
suppressPackageStartupMessages({
  library(ggplot2)
  library(dplyr)
  library(tibble)
  library(stringr)
})

# 创建测试数据
bp_test_data <- data.frame(
  Description = c("oxidative stress response", "reactive oxygen species metabolic process", "cellular response to oxidative stress"),
  p.adjust = c(0.001, 0.002, 0.003),
  Count = c(25, 18, 22),
  ONTOLOGY = "BP"
)

cat("✓ 测试数据创建完成\n")

# ==============================================================================
# 1. 完全复制原始分开版本函数
# ==============================================================================

cat("\n=== 1. 原始分开版本函数 ===\n")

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

# ==============================================================================
# 2. 完全复制原始合并版本函数
# ==============================================================================

cat("\n=== 2. 原始合并版本函数 ===\n")

# 定义颜色方案
pal <- c('#7bc4e2', '#acd372', '#fbb05b')
names(pal) <- c('BP', 'CC', 'MF')

# 选择terms函数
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

# 筛选terms函数
filter_selected_terms_original <- function(go_data, selected_terms) {
  filtered_data <- data.frame()

  for(ontology in c("BP", "CC", "MF")) {
    ontology_data <- go_data[go_data$ONTOLOGY == ontology, ]
    terms_to_select <- selected_terms[[ontology]]

    if(length(terms_to_select) > 0) {
      selected_data <- ontology_data[ontology_data$Description %in% terms_to_select, ]

      if(nrow(selected_data) > 0) {
        selected_data <- selected_data[order(selected_data$p.adjust), ]
        filtered_data <- rbind(filtered_data, selected_data)
      }
    }
  }

  return(filtered_data)
}

# 可视化函数 - 完全复制原始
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

# ==============================================================================
# 3. 生成测试图片
# ==============================================================================

cat("\n=== 3. 生成测试图片 ===\n")

# 创建输出目录
output_dir <- "~/Desktop/alignment_test"
dir.create(output_dir, recursive = TRUE, showWarnings = FALSE)

# 生成分开版本
cat("生成分开版本...\n")
p_bp_original <- create_go_plot_original(bp_test_data, "GO_BP", fill_color = "#74c476")
ggsave(file.path(output_dir, "GO_BP_enrichment_original.png"), plot = p_bp_original, width = 11, height = 8, dpi = 300)

# 生成合并版本
cat("生成合并版本...\n")
my_selected_terms <- select_terms_original(bp_test_data, limit = 5)
filtered_data <- filter_selected_terms_original(bp_test_data, my_selected_terms)
p_combined_original <- plot_go_enrichment_original(filtered_data)
ggsave(file.path(output_dir, "GO_combined_original.png"), plot = p_combined_original, width = 12, height = 10, dpi = 300)

cat("✓ 原始版本测试图片生成完成\n")

# ==============================================================================
# 4. 使用Skill函数生成对比
# ==============================================================================

cat("\n=== 4. 使用Skill函数生成对比 ===\n")

# 加载skill函数
source("go_visualization_separate.R")
source("go_visualization_combined.R")

# 创建skill输出目录
skill_dir <- "~/Desktop/alignment_test/Skill"
dir.create(skill_dir, recursive = TRUE, showWarnings = FALSE)

# 生成skill分开版本
cat("生成分开版本(Skill)...\n")
skill_plots <- create_all_separate_go_plots(
  bp_data = bp_test_data,
  cc_data = NULL,
  mf_data = NULL,
  output_dir = skill_dir,
  filename_prefix = "Skill_GO",
  width = 11,
  height = 8
)

# 生成skill合并版本
cat("生成合并版本(Skill)...\n")
skill_combined_plot <- create_combined_go_plot(
  go_data = bp_test_data,
  output_dir = skill_dir,
  filename_prefix = "Skill"
)

cat("✓ Skill版本测试图片生成完成\n")

# ==============================================================================
# 5. 文件大小对比
# ==============================================================================

cat("\n=== 5. 文件大小对比 ===\n")

original_bp_size <- file.info(file.path(output_dir, "GO_BP_enrichment_original.png"))$size
skill_bp_size <- file.info(file.path(skill_dir, "Skill_GO_BP_enrichment.png"))$size

original_combined_size <- file.info(file.path(output_dir, "GO_combined_original.png"))$size
skill_combined_size <- file.info(file.path(skill_dir, "Skill_Visualization.png"))$size

cat("分开版本对比:\n")
cat(sprintf("  原始: %8d bytes\n", original_bp_size))
cat(sprintf("  Skill: %8d bytes", skill_bp_size))
if(original_bp_size == skill_bp_size) {
  cat(" ✅ 相同\n")
} else {
  diff_pct <- round(abs(skill_bp_size - original_bp_size) / original_bp_size * 100, 1)
  cat(sprintf(" ❌ 不同 (%.1f%%)\n", diff_pct))
}

cat("\n合并版本对比:\n")
cat(sprintf("  原始: %8d bytes\n", original_combined_size))
cat(sprintf("  Skill: %8d bytes", skill_combined_size))
if(original_combined_size == skill_combined_size) {
  cat(" ✅ 相同\n")
} else {
  diff_pct <- round(abs(skill_combined_size - original_combined_size) / original_combined_size * 100, 1)
  cat(sprintf(" ❌ 不同 (%.1f%%)\n", diff_pct))
}

cat("\n✓✓✓ 对齐测试完成！✓✓✓\n")
cat("请检查桌面 ~/Desktop/alignment_test/ 文件夹\n")