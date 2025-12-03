# ==============================================================================
# GO可视化对比测试 - Skill vs 原始脚本
# ==============================================================================

cat("=== 开始GO可视化对比测试 ===\n")

# 加载必要的包
suppressPackageStartupMessages({
  library(ggplot2)
  library(dplyr)
  library(tibble)
})

# 创建相同的测试数据
set.seed(123)  # 确保可重现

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

cat("✓ 测试数据创建完成\n")

# ==============================================================================
# 1. 使用Skill函数生成图片
# ==============================================================================

cat("\n=== 1. 使用Skill函数生成图片 ===\n")

# 加载skill函数
source("go_visualization_separate.R")
source("go_visualization_combined.R")

# Skill分开版本
skill_separate_plots <- create_all_separate_go_plots(
  bp_data = bp_test_data,
  cc_data = cc_test_data,
  mf_data = mf_test_data,
  output_dir = "~/Desktop/go_comparison_test",
  filename_prefix = "Skill_Separate",
  width = 11,
  height = 8
)

# Skill合并版本
skill_combined_plot <- create_combined_go_plot(
  go_data = rbind(bp_test_data, cc_test_data, mf_test_data),
  output_dir = "~/Desktop/go_comparison_test",
  filename_prefix = "Skill_Combined"
)

cat("✓ Skill函数图片生成完成\n")

# ==============================================================================
# 2. 使用原始脚本逻辑生成图片（复制原始函数）
# ==============================================================================

cat("\n=== 2. 使用原始脚本逻辑生成图片 ===\n")

# 原始分开版本函数（从visualize_GO_enrichment.R复制）
create_original_separate_plot <- function(data, ontology_name, fill_color = "#74c476") {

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

# 生成原始分开版本图片
original_bp_plot <- create_original_separate_plot(bp_test_data, "BP", "#74c476")
original_cc_plot <- create_original_separate_plot(cc_test_data, "CC", "#6baed6")
original_mf_plot <- create_original_separate_plot(mf_test_data, "MF", "#fd8d3c")

# 保存原始分开版本
ggsave("~/Desktop/go_comparison_test/Original_Separate_BP_enrichment.png",
       original_bp_plot, width = 11, height = 8, dpi = 300)
ggsave("~/Desktop/go_comparison_test/Original_Separate_CC_enrichment.png",
       original_cc_plot, width = 11, height = 8, dpi = 300)
ggsave("~/Desktop/go_comparison_test/Original_Separate_MF_enrichment.png",
       original_mf_plot, width = 11, height = 8, dpi = 300)

# 原始合并版本函数（从visualize_proteome_go_desktop.R复制）
create_original_combined_plot <- function(go_data) {

  # 选择terms函数 - 氧化应激优先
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

  # 筛选terms
  my_selected_terms <- select_terms_original(go_data, limit = 5)

  filtered_data <- data.frame()
  for(ontology in c("BP", "CC", "MF")) {
    ontology_data <- go_data[go_data$ONTOLOGY == ontology, ]
    terms_to_select <- my_selected_terms[[ontology]]

    if(length(terms_to_select) > 0) {
      selected_data <- ontology_data[ontology_data$Description %in% terms_to_select, ]
      if(nrow(selected_data) > 0) {
        selected_data <- selected_data[order(selected_data$p.adjust), ]
        filtered_data <- rbind(filtered_data, selected_data)
      }
    }
  }

  # 创建图形
  pal <- c('#7bc4e2', '#acd372', '#fbb05b')
  names(pal) <- c('BP', 'CC', 'MF')

  use_pathway <- filtered_data %>%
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

  # 检查是否有gground，没有则用基础版本
  if (requireNamespace("gground", quietly = TRUE) && requireNamespace("ggprism", quietly = TRUE)) {
    p <- use_pathway %>%
      ggplot(aes(-log10(p.adjust), y = index, fill = ONTOLOGY)) +
      gground::geom_round_col(aes(y = Description), width = 0.6, alpha = 0.8) +
      geom_text(aes(x = 0.05, label = Description), hjust = 0, size = 4) +
      geom_point(aes(x = -width, size = Count), shape = 21) +
      geom_text(aes(x = -width, label = Count), size = 3) +
      scale_size_continuous(name = 'Count', range = c(5, 12)) +
      gground::geom_round_rect(
        aes(xmin = xmin, xmax = xmax, ymin = ymin, ymax = ymax, fill = ONTOLOGY),
        data = rect.data, radius = unit(2, 'mm'), inherit.aes = FALSE
      ) +
      geom_text(
        aes(x = (xmin + xmax) / 2, y = (ymin + ymax) / 2, label = ONTOLOGY),
        data = rect.data, inherit.aes = FALSE, size = 4, fontface = 'plain'
      ) +
      geom_segment(aes(x = 0, y = 0, xend = xaxis_max, yend = 0), linewidth = 0.5, inherit.aes = FALSE) +
      labs(y = NULL, x = "-log10(p.adjust)") +
      scale_fill_manual(name = 'Category', values = pal) +
      scale_colour_manual(values = pal) +
      scale_x_continuous(breaks = seq(0, xaxis_max, 2), expand = expansion(c(0, 0))) +
      ggprism::theme_prism() +
      theme(
        axis.text.y = element_blank(), axis.line = element_blank(),
        axis.ticks.y = element_blank(), legend.title = element_text(face = "plain"),
        axis.title.x = element_text(face = "plain"), axis.text.x = element_text(face = "plain"),
        legend.text = element_text(face = "plain"), axis.ticks.x = element_line(linewidth = 0.5)
      )
  } else {
    p <- use_pathway %>%
      ggplot(aes(-log10(p.adjust), y = index, fill = ONTOLOGY)) +
      geom_col(aes(y = Description), width = 0.6, alpha = 0.8) +
      geom_text(aes(x = 0.05, label = Description), hjust = 0, size = 4) +
      geom_point(aes(x = -width, size = Count), shape = 21) +
      geom_text(aes(x = -width, label = Count), size = 3) +
      scale_size_continuous(name = 'Count', range = c(5, 12)) +
      geom_rect(
        aes(xmin = xmin, xmax = xmax, ymin = ymin, ymax = ymax, fill = ONTOLOGY),
        data = rect.data, inherit.aes = FALSE, alpha = 0.8
      ) +
      geom_text(
        aes(x = (xmin + xmax) / 2, y = (ymin + ymax) / 2, label = ONTOLOGY),
        data = rect.data, inherit.aes = FALSE, size = 4, fontface = 'plain'
      ) +
      annotate("segment", x = 0, y = 0, xend = xaxis_max, yend = 0, linewidth = 0.5) +
      labs(y = NULL, x = "-log10(p.adjust)") +
      scale_fill_manual(name = 'Category', values = pal) +
      scale_x_continuous(breaks = seq(0, xaxis_max, 2), expand = expansion(c(0, 0))) +
      theme_minimal() +
      theme(
        axis.text.y = element_blank(), axis.line = element_blank(),
        axis.ticks.y = element_blank(), legend.title = element_text(face = "plain"),
        axis.title.x = element_text(face = "plain"), axis.text.x = element_text(face = "plain"),
        legend.text = element_text(face = "plain"), axis.ticks.x = element_line(linewidth = 0.5)
      )
  }

  return(p)
}

# 生成原始合并版本图片
original_combined_plot <- create_original_combined_plot(rbind(bp_test_data, cc_test_data, mf_test_data))
ggsave("~/Desktop/go_comparison_test/Original_Combined_Visualization.png",
       original_combined_plot, width = 12, height = 10, dpi = 300)

cat("✓ 原始脚本图片生成完成\n")

# ==============================================================================
# 3. 生成对比报告
# ==============================================================================

cat("\n=== 3. 生成对比报告 ===\n")

# 列出所有生成的文件
generated_files <- list.files("~/Desktop/go_comparison_test", pattern = "\\.png$", full.names = FALSE)
cat("生成的对比图片:\n")
for (file in generated_files) {
  file_path <- file.path("~/Desktop/go_comparison_test", file)
  file_size <- file.info(file_path)$size
  cat("  -", file, "(", round(file_size/1024, 1), "KB)\n")
}

cat("\n=== 对比说明 ===\n")
cat("Skill_Separate_* vs Original_Separate_* : 应该看起来完全相同\n")
cat("Skill_Combined_* vs Original_Combined_* : 应该看起来完全相同\n")
cat("\n请检查桌面的 go_comparison_test 文件夹中的图片对比\n")

cat("\n✓✓✓ 对比测试完成！✓✓✓\n")