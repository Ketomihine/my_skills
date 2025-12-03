# ==============================================================================
# GO富集分析可视化函数 - 分开版本 (Separate GO Plots)
# 从 visualize_GO_enrichment.R 完全原样复制，所有参数保持不变
# ==============================================================================

suppressPackageStartupMessages({
  library(ggplot2)
  library(dplyr)
})

#' 创建GO富集可视化图 - 完全复制原始函数
#'
#' @param data GO富集结果数据框
#' @param ontology_name GO类别名称
#' @param fill_color 填充颜色
#' @param width 图形宽度
#' @param height 图形高度
#'
#' @return ggplot对象
create_go_plot <- function(data, ontology_name, fill_color = "#74c476",
                          width = 11, height = 8) {

  # 按p.adjust排序（从上往下：最显著的在最上方） - 完全复制原始逻辑
  plot_data <- data %>%
    arrange(p.adjust) %>%
    mutate(Description = factor(Description, levels = rev(unique(Description))),
           ONTOLOGY = ontology_name)

  # 创建图形 - 完全复制原始代码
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

    # Scales - 完全复制原始设置
    scale_x_continuous(expand = expansion(mult = c(0, 0.25))) +
    scale_fill_manual(values = setNames(fill_color, ontology_name),
                     name = "ONTOLOGY",
                     guide = guide_legend(
                       override.aes = list(shape = 22, size = 4),
                       title.position = "top",
                       keywidth = unit(0.8, "cm"),
                       keyheight = unit(0.8, "cm")
                     )) +
    # 🔧 用户可调整的点大小范围 - 解决区分度问题
    # 如果点大小区分度不够，请修改这里的range参数：
    # - range = c(5, 8.5)  # 原始设置，区分度较小
    # - range = c(3, 12)  # 改进设置，区分度更大 (当前)
    # - range = c(2, 15)  # 极大区分度，适合Count范围很宽的情况
    scale_size(range = c(3, 12),
               name = "Count",
               guide = guide_legend(
                 override.aes = list(fill = "black", color = "black", shape = 21),
                 title.position = "top",
                 keywidth = unit(0.8, "cm"),
                 keyheight = unit(0.8, "cm")
               )) +

    # Labels - 完全复制原始设置
    labs(x = "-log10(p.adjust)", y = "Description") +

    # Theme - 完全复制原始主题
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

#' 批量创建三个GO类别的分开可视化 - 使用原始脚本的颜色方案
#'
#' @param bp_data BP类别数据
#' @param cc_data CC类别数据
#' @param mf_data MF类别数据
#' @param output_dir 输出目录
#' @param filename_prefix 文件名前缀
#' @param width 图形宽度
#' @param height 图形高度
#'
#' @return 包含三个ggplot对象的列表
create_all_separate_go_plots <- function(bp_data,
                                        cc_data,
                                        mf_data,
                                        output_dir = ".",
                                        filename_prefix = "GO",
                                        width = 11,
                                        height = 8) {

  cat("\n=== 开始创建分开的GO富集可视化 ===\n")
  cat("输出目录:", output_dir, "\n")
  cat("文件名前缀:", filename_prefix, "\n\n")

  plots <- list()

  # 使用原始脚本的颜色方案 - 完全一致
  colors <- list(
    "BP" = "#74c476",  # 绿色 - 与原始相同
    "CC" = "#f46d43",  # 橙色 - 与原始相同
    "MF" = "#41b6c4"   # 蓝色 - 与原始相同
  )

  # 创建输出目录
  if (!dir.exists(output_dir)) {
    dir.create(output_dir, recursive = TRUE, showWarnings = FALSE)
  }

  # 创建BP图 - 使用原始函数
  if (!is.null(bp_data) && nrow(bp_data) > 0) {
    cat("生成GO BP图...\n")
    p_bp <- create_go_plot(bp_data, "GO_BP", fill_color = colors$BP, width = width, height = height)

    # 保存 - 使用原始命名方式
    ggsave(file.path(output_dir, paste0(filename_prefix, "_BP_enrichment.svg")),
           plot = p_bp, width = width, height = height)
    ggsave(file.path(output_dir, paste0(filename_prefix, "_BP_enrichment.pdf")),
           plot = p_bp, width = width, height = height)
    ggsave(file.path(output_dir, paste0(filename_prefix, "_BP_enrichment.png")),
           plot = p_bp, width = width, height = height, dpi = 300)

    cat("  ✓ 已保存:", paste0(filename_prefix, "_BP_enrichment.{svg,pdf,png}"), "\n")
    plots$BP <- p_bp
  }

  # 创建CC图 - 使用原始函数
  if (!is.null(cc_data) && nrow(cc_data) > 0) {
    cat("生成GO CC图...\n")
    p_cc <- create_go_plot(cc_data, "GO_CC", fill_color = colors$CC, width = width, height = height)

    # 保存 - 使用原始命名方式
    ggsave(file.path(output_dir, paste0(filename_prefix, "_CC_enrichment.svg")),
           plot = p_cc, width = width, height = height)
    ggsave(file.path(output_dir, paste0(filename_prefix, "_CC_enrichment.pdf")),
           plot = p_cc, width = width, height = height)
    ggsave(file.path(output_dir, paste0(filename_prefix, "_CC_enrichment.png")),
           plot = p_cc, width = width, height = height, dpi = 300)

    cat("  ✓ 已保存:", paste0(filename_prefix, "_CC_enrichment.{svg,pdf,png}"), "\n")
    plots$CC <- p_cc
  }

  # 创建MF图 - 使用原始函数
  if (!is.null(mf_data) && nrow(mf_data) > 0) {
    cat("生成GO MF图...\n")
    p_mf <- create_go_plot(mf_data, "GO_MF", fill_color = colors$MF, width = width, height = height)

    # 保存 - 使用原始命名方式
    ggsave(file.path(output_dir, paste0(filename_prefix, "_MF_enrichment.svg")),
           plot = p_mf, width = width, height = height)
    ggsave(file.path(output_dir, paste0(filename_prefix, "_MF_enrichment.pdf")),
           plot = p_mf, width = width, height = height)
    ggsave(file.path(output_dir, paste0(filename_prefix, "_MF_enrichment.png")),
           plot = p_mf, width = width, height = height, dpi = 300)

    cat("  ✓ 已保存:", paste0(filename_prefix, "_MF_enrichment.{svg,pdf,png}"), "\n")
    plots$MF <- p_mf
  }

  cat("\n✓✓✓ 所有可能的GO类别可视化完成！✓✓✓\n")
  cat("生成的类别:", paste(names(plots), collapse = ", "), "\n")

  return(plots)
}

cat("分开GO可视化函数加载完成！\n")