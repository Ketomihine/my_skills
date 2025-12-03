# ==============================================================================
# 精确对比测试 - 使用完全原样的原始函数和skill函数
# ==============================================================================

cat("=== 开始精确对比测试 ===\n")

# 加载必要的包
suppressPackageStartupMessages({
  library(ggplot2)
  library(dplyr)
})

# 创建相同的测试数据
set.seed(123)

# 简化的测试数据（5个每个类别）
bp_test_data <- data.frame(
  Description = c(
    "oxidative stress response",
    "reactive oxygen species metabolic process",
    "cellular response to oxidative stress",
    "antioxidant activity",
    "regulation of reactive oxygen species metabolic process"
  ),
  p.adjust = c(0.001, 0.002, 0.003, 0.005, 0.008),
  Count = c(25, 18, 22, 15, 12)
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
  Count = c(20, 16, 12, 8, 15)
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
  Count = c(30, 12, 8, 6, 5)
)

cat("✓ 测试数据创建完成\n")

# ==============================================================================
# 1. 原始函数 - 完全复制自visualize_GO_enrichment.R
# ==============================================================================

cat("\n=== 1. 使用原始函数生成图片 ===\n")

# 完全复制原始函数 - 一个字符都不改
create_go_plot_original <- function(data, ontology_name, fill_color = "#74c476",
                                   width = 11, height = 8) {

  # 按p.adjust排序（从上往下：最显著的在最上方）
  plot_data <- data %>%
    arrange(p.adjust) %>%
    mutate(Description = factor(Description, levels = rev(unique(Description))),
           ONTOLOGY = ontology_name)

  # 创建图形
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

    # Scales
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

    # Labels
    labs(x = "-log10(p.adjust)", y = "Description") +

    # Theme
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

# 创建输出目录
output_dir_original <- "~/Desktop/exact_comparison_test/Original"
dir.create(output_dir_original, recursive = TRUE, showWarnings = FALSE)

# 使用原始颜色方案
cat("生成GO BP图...\n")
p_bp_original <- create_go_plot_original(bp_test_data, "GO_BP", fill_color = "#74c476")
ggsave(file.path(output_dir_original, "GO_BP_enrichment.png"), plot = p_bp_original, width = 11, height = 8, dpi = 300)

cat("生成GO CC图...\n")
p_cc_original <- create_go_plot_original(cc_test_data, "GO_CC", fill_color = "#f46d43")
ggsave(file.path(output_dir_original, "GO_CC_enrichment.png"), plot = p_cc_original, width = 11, height = 8, dpi = 300)

cat("生成GO MF图...\n")
p_mf_original <- create_go_plot_original(mf_test_data, "GO_MF", fill_color = "#41b6c4")
ggsave(file.path(output_dir_original, "GO_MF_enrichment.png"), plot = p_mf_original, width = 11, height = 8, dpi = 300)

cat("✓ 原始函数图片生成完成\n")

# ==============================================================================
# 2. Skill函数
# ==============================================================================

cat("\n=== 2. 使用Skill函数生成图片 ===\n")

# 加载skill函数
source("go_visualization_separate.R")

# 创建输出目录
output_dir_skill <- "~/Desktop/exact_comparison_test/Skill"
dir.create(output_dir_skill, recursive = TRUE, showWarnings = FALSE)

# 使用skill函数
skill_plots <- create_all_separate_go_plots(
  bp_data = bp_test_data,
  cc_data = cc_test_data,
  mf_data = mf_test_data,
  output_dir = output_dir_skill,
  filename_prefix = "GO",
  width = 11,
  height = 8
)

cat("✓ Skill函数图片生成完成\n")

# ==============================================================================
# 3. 对比验证
# ==============================================================================

cat("\n=== 3. 验证对比结果 ===\n")

# 检查文件大小
original_files <- list.files(output_dir_original, pattern = "\\.png$", full.names = TRUE)
skill_files <- list.files(output_dir_skill, pattern = "\\.png$", full.names = TRUE)

cat("\n文件大小对比:\n")
for(i in 1:length(original_files)) {
  orig_size <- file.info(original_files[i])$size
  skill_size <- file.info(skill_files[i])$size
  orig_name <- basename(original_files[i])
  skill_name <- basename(skill_files[i])

  cat(sprintf("%-25s: %8d bytes\n", orig_name, orig_size))
  cat(sprintf("%-25s: %8d bytes", skill_name, skill_size))

  if(orig_size == skill_size) {
    cat(" ✅ 相同\n")
  } else {
    diff_pct <- round(abs(skill_size - orig_size) / orig_size * 100, 1)
    cat(sprintf(" ❌ 不同 (%.1f%% 差异)\n", diff_pct))
  }
}

cat("\n=== 数据验证 ===\n")

# 验证BP数据排序
cat("BP数据排序 (原始 vs Skill应该相同):\n")
bp_sorted <- bp_test_data %>% arrange(p.adjust)
for(i in 1:nrow(bp_sorted)) {
  cat(sprintf("  %d. %s (p=%.3f, count=%d)\n", i,
              bp_sorted$Description[i], bp_sorted$p.adjust[i], bp_sorted$Count[i]))
}

cat("\n✓✓✓ 精确对比测试完成！✓✓✓\n")
cat("请检查桌面 ~/Desktop/exact_comparison_test/ 文件夹\n")
cat("Original/ 和 Skill/ 文件夹中的图片应该完全相同\n")