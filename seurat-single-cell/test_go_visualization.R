# ==============================================================================
# GO可视化功能测试脚本
# ==============================================================================

cat("=== GO可视化功能测试开始 ===\n\n")

# 加载必要的包
suppressPackageStartupMessages({
  library(ggplot2)
  library(dplyr)
  library(tibble)
})

# 加载可视化函数
source("go_visualization_separate.R")
source("go_visualization_combined.R")

# 创建测试目录
test_dir <- "test_go_results"
if (!dir.exists(test_dir)) {
  dir.create(test_dir, recursive = TRUE)
}

cat("=== 1. 创建测试数据 ===\n")

# 创建测试GO数据
set.seed(123) # 确保可重现

# BP测试数据
bp_test_data <- data.frame(
  Description = c(
    "oxidative stress response",
    "reactive oxygen species metabolic process",
    "cellular response to oxidative stress",
    "antioxidant activity",
    "regulation of reactive oxygen species metabolic process",
    "cellular oxidant detoxification",
    "response to oxidative stress",
    "detoxification of reactive oxygen species",
    "regulation of antioxidant activity",
    "oxidation-reduction process"
  ),
  p.adjust = c(0.001, 0.002, 0.003, 0.005, 0.008, 0.012, 0.015, 0.020, 0.025, 0.030),
  Count = c(25, 18, 22, 15, 12, 8, 20, 10, 6, 14),
  ONTOLOGY = "BP"
)

# CC测试数据
cc_test_data <- data.frame(
  Description = c(
    "mitochondrial matrix",
    "mitochondrial inner membrane",
    "cytosol",
    "peroxisome",
    "extracellular space",
    "cell surface",
    "nucleoplasm",
    "cytoplasm",
    "membrane",
    "organelle lumen"
  ),
  p.adjust = c(0.0015, 0.0035, 0.006, 0.009, 0.013, 0.017, 0.022, 0.028, 0.035, 0.042),
  Count = c(20, 16, 12, 8, 15, 10, 18, 14, 9, 7),
  ONTOLOGY = "CC"
)

# MF测试数据
mf_test_data <- data.frame(
  Description = c(
    "oxidoreductase activity",
    "antioxidant activity",
    "peroxidase activity",
    "catalase activity",
    "superoxide dismutase activity",
    "oxidoreductase activity, acting on peroxide as acceptor",
    "electron transfer activity",
    "binding",
    "protein binding",
    "enzyme binding"
  ),
  p.adjust = c(0.002, 0.004, 0.007, 0.011, 0.016, 0.021, 0.026, 0.032, 0.038, 0.045),
  Count = c(30, 12, 8, 6, 5, 4, 15, 25, 18, 10),
  ONTOLOGY = "MF"
)

# 保存测试数据为CSV格式（模拟原始数据格式）
write.csv(bp_test_data, file.path(test_dir, "Proteome_GO_BP.csv"), row.names = FALSE)
write.csv(cc_test_data, file.path(test_dir, "Proteome_GO_CC.csv"), row.names = FALSE)
write.csv(mf_test_data, file.path(test_dir, "Proteome_GO_MF.csv"), row.names = FALSE)

cat("✓ 测试数据创建完成\n")
cat("  - BP:", nrow(bp_test_data), "条记录\n")
cat("  - CC:", nrow(cc_test_data), "条记录\n")
cat("  - MF:", nrow(mf_test_data), "条记录\n\n")

cat("=== 2. 测试分开版本的GO可视化 ===\n")

# 测试分开版本
separate_plots <- create_all_separate_go_plots(
  bp_data = bp_test_data,
  cc_data = cc_test_data,
  mf_data = mf_test_data,
  output_dir = test_dir,
  filename_prefix = "Test_Go_Separate",
  width = 11,
  height = 8
)

cat("✓ 分开版本测试完成\n")
cat("生成的图形:", paste(names(separate_plots), collapse = ", "), "\n\n")

cat("=== 3. 测试合并版本的GO可视化 ===\n")

# 测试合并版本
combined_plot <- create_combined_go_plot(
  go_data = rbind(bp_test_data, cc_test_data, mf_test_data),
  output_dir = test_dir,
  filename_prefix = "Test_Go_Combined"
)

cat("✓ 合并版本测试完成\n\n")

cat("=== 4. 验证生成的文件 ===\n")

# 列出生成的文件
generated_files <- list.files(test_dir, pattern = "\\.(svg|png|pdf)$", full.names = FALSE)
cat("生成的文件:\n")
for (file in generated_files) {
  file_path <- file.path(test_dir, file)
  file_size <- file.info(file_path)$size
  cat("  -", file, "(", round(file_size/1024, 1), "KB)\n")
}

cat("\n=== 5. 显示测试数据统计 ===\n")

# 显示每个类别的最显著terms
cat("\n最显著的GO terms (按p.adjust排序):\n")
for (ontology in c("BP", "CC", "MF")) {
  data <- get(paste0(tolower(ontology), "_test_data"))
  top_term <- data[order(data$p.adjust), ][1, ]
  cat(ontology, ":", top_term$Description, "(p.adjust =", top_term$p.adjust, ")\n")
}

cat("\n✓✓✓ 所有测试完成！✓✓✓\n")
cat("测试结果保存在目录:", test_dir, "\n")
cat("请检查生成的SVG、PNG、PDF文件以验证可视化效果。\n")