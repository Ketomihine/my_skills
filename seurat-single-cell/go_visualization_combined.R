#!/usr/bin/env Rscript
# Proteome GO富集结果可视化 - fc1.189版本

cat("=== 加载必要的包 ===\n")
library(gground)
library(ggprism)
library(tidyverse)

# 定义颜色方案（与stroke_scripts工作版本一致）
pal <- c('#7bc4e2', '#acd372', '#fbb05b')  # 蓝、绿、橙
names(pal) <- c('BP', 'CC', 'MF')

cat("包加载完成！\n")

# 数据读取函数
read_go_results <- function(base_dir = ".") {

  bp_file <- file.path(base_dir, "Proteome_GO_BP.csv")
  cc_file <- file.path(base_dir, "Proteome_GO_CC.csv")
  mf_file <- file.path(base_dir, "Proteome_GO_MF.csv")

  go_data <- data.frame()

  if(file.exists(bp_file)) {
    bp_data <- read.csv(bp_file)
    bp_data$ONTOLOGY <- "BP"
    go_data <- rbind(go_data, bp_data)
    cat("读取BP文件:", nrow(bp_data), "条记录\n")
  }

  if(file.exists(cc_file)) {
    cc_data <- read.csv(cc_file)
    cc_data$ONTOLOGY <- "CC"
    go_data <- rbind(go_data, cc_data)
    cat("读取CC文件:", nrow(cc_data), "条记录\n")
  }

  if(file.exists(mf_file)) {
    mf_data <- read.csv(mf_file)
    mf_data$ONTOLOGY <- "MF"
    go_data <- rbind(go_data, mf_data)
    cat("读取MF文件:", nrow(mf_data), "条记录\n")
  }

  cat("成功读取GO结果，共", nrow(go_data), "条记录\n")
  return(go_data)
}

# Terms筛选函数
filter_selected_terms <- function(go_data, selected_terms) {

  filtered_data <- data.frame()

  for(ontology in c("BP", "CC", "MF")) {
    ontology_data <- go_data[go_data$ONTOLOGY == ontology, ]
    terms_to_select <- selected_terms[[ontology]]

    if(length(terms_to_select) > 0) {
      selected_data <- ontology_data[ontology_data$Description %in% terms_to_select, ]

      if(nrow(selected_data) > 0) {
        selected_data <- selected_data[order(selected_data$p.adjust), ]
        filtered_data <- rbind(filtered_data, selected_data)
        cat("类别", ontology, "找到了", nrow(selected_data), "个指定terms\n")
      }
    }
  }

  return(filtered_data)
}

select_terms <- function(go_data, limit = 5) {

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

# 可视化函数
plot_go_enrichment <- function(use_pathway) {

  use_pathway <- use_pathway %>%
    mutate(ONTOLOGY = factor(ONTOLOGY, levels = c('MF', 'CC', 'BP'))) %>%
    arrange(ONTOLOGY, desc(p.adjust)) %>%  # 每个ONTOLOGY组内按p.adjust降序
    group_by(ONTOLOGY) %>%
    mutate(Description = factor(Description, levels = Description)) %>%
    ungroup() %>%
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
    scale_fill_manual(name = 'Category', values = pal, breaks = c('MF', 'CC', 'BP')) +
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

cat("\n所有函数定义完成！\n\n")

#' 创建合并的GO富集可视化 - 使用原始脚本的完整流程
#'
#' @param go_data GO数据
#' @param output_dir 输出目录
#' @param filename_prefix 文件名前缀
#'
#' @return ggplot对象
create_combined_go_plot <- function(go_data,
                                   output_dir = ".",
                                   filename_prefix = "Proteome_GO") {

  cat("=== 读取Proteome GO数据 ===\n")

  # 选择要展示的terms（每类选5个）
  cat("\n=== 选择要可视化的GO terms ===\n")
  my_selected_terms <- select_terms(go_data, limit = 5)

  filtered_data <- filter_selected_terms(go_data, my_selected_terms)

  cat("\n=== 创建可视化 ===\n")
  plot <- plot_go_enrichment(filtered_data)

  cat("\n=== 保存图片到输出目录 ===\n")
  if (!dir.exists(output_dir)) {
    dir.create(output_dir, recursive = TRUE)
  }

  ggsave(
    filename = file.path(output_dir, paste0(filename_prefix, "_Visualization.svg")),
    plot = plot,
    width = 12,
    height = 10
  )

  ggsave(
    filename = file.path(output_dir, paste0(filename_prefix, "_Visualization.png")),
    plot = plot,
    width = 12,
    height = 10,
    dpi = 300
  )

  ggsave(
    filename = file.path(output_dir, paste0(filename_prefix, "_Visualization.pdf")),
    plot = plot,
    width = 12,
    height = 10
  )

  cat("\n✓✓✓ 完成！Proteome GO可视化图片已保存到输出目录 ✓✓✓\n")
  cat("  -", paste0(filename_prefix, "_Visualization.svg"), "\n")
  cat("  -", paste0(filename_prefix, "_Visualization.png"), "\n")
  cat("  -", paste0(filename_prefix, "_Visualization.pdf"), "\n")

  return(plot)
}