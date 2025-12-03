# ==============================================================================
# 简化对比测试 - 只测试分开版本（保证能在任何环境运行）
# ==============================================================================

cat("=== 开始简化对比测试（分开版本）===\n")

# 加载必要的包
suppressPackageStartupMessages({
  library(ggplot2)
  library(dplyr)
  library(tibble)
})

# 创建相同的测试数据
set.seed(123)

# BP测试数据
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

# CC测试数据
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

# MF测试数据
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
# 1. 使用Skill函数生成图片
# ==============================================================================

cat("\n=== 1. 使用Skill函数生成图片 ===\n")

source("go_visualization_separate.R")

skill_plots <- create_all_separate_go_plots(
  bp_data = bp_test_data,
  cc_data = cc_test_data,
  mf_data = mf_test_data,
  output_dir = "~/Desktop/go_comparison_test",
  filename_prefix = "Skill",
  width = 11,
  height = 8
)

cat("✓ Skill函数图片生成完成\n")

# ==============================================================================
# 2. 使用原始脚本逻辑生成图片（完全复制）
# ==============================================================================

cat("\n=== 2. 使用原始脚本逻辑生成图片 ===\n")

# 原始函数（从visualize_GO_enrichment.R完全复制）
create_original_plot <- function(data, ontology_name, fill_color = "#74c476") {

  # 按p.adjust排序（从上往下：最显著的在最上方）
  plot_data <- data %>%
    arrange(p.adjust) %>%
    mutate(Description = factor(Description, levels = rev(unique(Description))),
           ONTOLOGY = ontology_name)

  # 创建图形 - 完全复制原始格式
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
                       keyheight = unit(0.5, "cm")
                     )) +
    scale_size_continuous(name = "Count", range = c(5, 12)) +

    labs(
      title = paste("GO", ontology_name, "Enrichment Analysis"),
      x = "-log10(p.adjust)",
      y = NULL,
      fill = "ONTOLOGY"
    ) +

    theme_minimal() +
    theme(
      plot.title = element_text(hjust = 0.5, size = 14, face = "bold"),
      axis.text.y = element_text(size = 10),
      axis.text.x = element_text(size = 10),
      axis.title.x = element_text(size = 12, face = "plain"),
      axis.title.y = element_blank(),
      legend.title = element_text(face = "bold"),
      legend.text = element_text(size = 10),
      legend.position = "top",
      panel.grid.major.y = element_blank(),
      panel.grid.minor.y = element_blank()
    )

  return(p)
}

# 生成原始版本图片
original_bp_plot <- create_original_plot(bp_test_data, "BP", "#74c476")
original_cc_plot <- create_original_plot(cc_test_data, "CC", "#6baed6")
original_mf_plot <- create_original_plot(mf_test_data, "MF", "#fd8d3c")

# 保存原始版本
ggsave("~/Desktop/go_comparison_test/Original_BP_enrichment.png",
       original_bp_plot, width = 11, height = 8, dpi = 300)
ggsave("~/Desktop/go_comparison_test/Original_CC_enrichment.png",
       original_cc_plot, width = 11, height = 8, dpi = 300)
ggsave("~/Desktop/go_comparison_test/Original_MF_enrichment.png",
       original_mf_plot, width = 11, height = 8, dpi = 300)

cat("✓ 原始脚本图片生成完成\n")

# ==============================================================================
# 3. 验证数据一致性
# ==============================================================================

cat("\n=== 3. 验证数据一致性 ===\n")

# 检查每个数据集的排序
cat("BP数据排序验证:\n")
bp_sorted <- bp_test_data %>% arrange(p.adjust)
for(i in 1:nrow(bp_sorted)) {
  cat(sprintf("  %d. %s (p=%.3f, count=%d)\n", i, bp_sorted$Description[i], bp_sorted$p.adjust[i], bp_sorted$Count[i]))
}

cat("\nCC数据排序验证:\n")
cc_sorted <- cc_test_data %>% arrange(p.adjust)
for(i in 1:nrow(cc_sorted)) {
  cat(sprintf("  %d. %s (p=%.3f, count=%d)\n", i, cc_sorted$Description[i], cc_sorted$p.adjust[i], cc_sorted$Count[i]))
}

cat("\nMF数据排序验证:\n")
mf_sorted <- mf_test_data %>% arrange(p.adjust)
for(i in 1:nrow(mf_sorted)) {
  cat(sprintf("  %d. %s (p=%.3f, count=%d)\n", i, mf_sorted$Description[i], mf_sorted$p.adjust[i], mf_sorted$Count[i]))
}

# ==============================================================================
# 4. 生成对比报告
# ==============================================================================

cat("\n=== 4. 生成对比报告 ===\n")

# 列出所有生成的文件
generated_files <- list.files("~/Desktop/go_comparison_test", pattern = "\\.png$", full.names = FALSE)
cat("\n桌面生成的对比图片:\n")
for (file in generated_files) {
  file_path <- file.path("~/Desktop/go_comparison_test", file)
  file_size <- file.info(file_path)$size
  cat("  -", file, "(", round(file_size/1024, 1), "KB)\n")
}

cat("\n=== 对比说明 ===\n")
cat("📊 Skill版本（左）vs 原始版本（右）应该看起来完全相同:\n")
cat("   Skill_BP_enrichment.png    vs    Original_BP_enrichment.png\n")
cat("   Skill_CC_enrichment.png    vs    Original_CC_enrichment.png\n")
cat("   Skill_MF_enrichment.png    vs    Original_MF_enrichment.png\n")

cat("\n🔍 检查要点:\n")
cat("   1. 条形图的宽度、位置、颜色应该完全相同\n")
cat("   2. 文字标签的位置、大小、字体应该完全相同\n")
cat("   3. 点的大小、位置、颜色应该完全相同\n")
cat("   4. 坐标轴范围、标签应该完全相同\n")
cat("   5. 图例位置、样式应该完全相同\n")

cat("\n✓✓✓ 分开版本对比测试完成！✓✓✓\n")
cat("请检查桌面的 go_comparison_test 文件夹\n")