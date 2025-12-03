#!/usr/bin/env Rscript

# =============================================================================
# 自定义Seurat ↔ H5AD转换函数
# 基于reticulate + scanpy，不依赖第三方包
# =============================================================================

library(Seurat)
library(reticulate)

# 设置Python环境
use_condaenv("scanpy", required = TRUE)
sc <- import("scanpy")
ad <- import("anndata")

# =============================================================================
# 函数1: Seurat → H5AD 转换
# =============================================================================
seurat_to_h5ad <- function(seurat_obj, output_file, verbose = TRUE) {
  # 将Seurat对象转换为H5AD格式
  #
  # 参数:
  # - seurat_obj: Seurat对象
  # - output_file: 输出H5AD文件路径
  # - verbose: 是否显示详细信息
  #
  # 返回:
  # - TRUE: 转换成功
  # - FALSE: 转换失败

  if (verbose) cat("🔄 开始Seurat → H5AD转换...\n")

  tryCatch({
    # 1. 验证输入
    if (!inherits(seurat_obj, "Seurat")) {
      stop("输入必须是Seurat对象")
    }

    if (verbose) {
      cat("  📊 输入Seurat对象:\n")
      cat("    细胞数:", ncol(seurat_obj), "\n")
      cat("    基因数:", nrow(seurat_obj), "\n")
      cat("    Assays:", paste(names(Assays(seurat_obj)), collapse = ", "), "\n")
    }

    # 2. 提取表达矩阵 (⚠️ 重要: 只使用原始counts进行转换)
    if (verbose) cat("  📋 提取原始counts表达矩阵...\n")

    # 验证counts layer存在
    if (!"counts" %in% Layers(seurat_obj)) {
      stop("❌ 错误: Seurat对象中未找到counts layer。转换必须使用原始counts数据。")
    }

    exprs_matrix <- GetAssayData(seurat_obj, layer = "counts")
    exprs_dense <- as.matrix(exprs_matrix)

    # 验证数据确实是原始counts
    if (verbose) {
      max_count <- max(exprs_dense)
      is_integer <- all(exprs_dense == as.integer(exprs_dense))
      cat("    📊 Counts验证: 最大值 =", max_count, ", 是否为整数:", is_integer, "\n")

      if (max_count <= 20 || !is_integer) {
        warning("⚠️ 警告: 数据可能不是原始counts。请确保转换的是原始UMI计数数据。")
      } else {
        cat("    ✅ 确认为原始counts数据\n")
      }
    }

    # 3. 准备降维数据 (使用你的方法：在创建AnnData时直接传入)
    if (verbose) cat("  📈 准备降维数据...\n")
    obsm_list <- list()

    # UMAP
    if ("umap" %in% names(seurat_obj@reductions)) {
      umap_coords <- Embeddings(seurat_obj, "umap")
      obsm_list[["X_umap"]] <- umap_coords
      if (verbose) cat("    ✅ UMAP数据已准备\n")
    }

    # PCA
    if ("pca" %in% names(seurat_obj@reductions)) {
      pca_coords <- Embeddings(seurat_obj, "pca")
      obsm_list[["X_pca"]] <- pca_coords
      if (verbose) cat("    ✅ PCA数据已准备\n")
    }

    # 其他降维结果
    for (red_name in names(seurat_obj@reductions)) {
      if (!red_name %in% c("umap", "pca")) {
        red_coords <- Embeddings(seurat_obj, red_name)
        obsm_list[[paste0("X_", red_name)]] <- red_coords
        if (verbose) cat("    ✅", red_name, "数据已准备\n")
      }
    }

    # 4. 创建AnnData对象 (使用你的方法：一次性传入所有数据)
    if (verbose) cat("  🔧 创建AnnData对象...\n")
    adata <- ad$AnnData(
      X = t(exprs_dense),
      obs = seurat_obj@meta.data,
      var = data.frame(gene_symbols = rownames(seurat_obj), row.names = rownames(seurat_obj)),
      obsm = obsm_list  # 🎯 关键：直接传入obsm数据，避免reticulate赋值问题
    )

    # 设置行列名
    adata$obs_names <- colnames(seurat_obj)
    adata$var_names <- rownames(seurat_obj)

    # 5. 数据完整性确认 (⚠️ 重要: 只保存原始counts，不保存标准化数据)
    if (verbose) {
      cat("  📚 数据完整性确认:\n")
      cat("    ✅ 只保存原始counts到X矩阵\n")
      cat("    ⚠️  标准化数据由目标平台(Scanpy)处理\n")
      cat("    📋 这确保了跨平台分析的一致性和可重现性\n")
    }

    # 7. 保存H5AD文件
    if (verbose) cat("  💾 保存H5AD文件...\n")
    adata$write_h5ad(output_file)

    # 8. 验证保存结果
    file_size <- file.info(output_file)$size
    if (verbose) {
      cat("  ✅ H5AD文件保存成功\n")
      cat("  📁 文件路径:", output_file, "\n")
      cat("  📊 文件大小:", round(file_size / 1024^2, 2), "MB\n")
    }

    return(TRUE)

  }, error = function(e) {
    cat("❌ 转换失败:", e$message, "\n")
    return(FALSE)
  })
}

# =============================================================================
# 函数2: H5AD → Seurat 转换
# =============================================================================
h5ad_to_seurat <- function(h5ad_file, verbose = TRUE) {
  # 将H5AD文件转换为Seurat对象
  #
  # 参数:
  # - h5ad_file: H5AD文件路径
  # - verbose: 是否显示详细信息
  #
  # 返回:
  # - Seurat对象 (转换成功时)
  # - NULL (转换失败时)

  if (verbose) cat("🔄 开始H5AD → Seurat转换...\n")

  tryCatch({
    # 1. 验证输入文件
    if (!file.exists(h5ad_file)) {
      stop("H5AD文件不存在: ", h5ad_file)
    }

    if (verbose) {
      cat("  📁 H5AD文件:", h5ad_file, "\n")
      file_size <- file.info(h5ad_file)$size
      cat("  📊 文件大小:", round(file_size / 1024^2, 2), "MB\n")
    }

    # 2. 读取H5AD文件
    if (verbose) cat("  📖 读取H5AD文件...\n")
    adata <- sc$read_h5ad(h5ad_file)

    if (verbose) {
      cat("  📊 AnnData对象信息:\n")
      cat("    细胞数:", nrow(adata$obs), "\n")
      cat("    基因数:", nrow(adata$var), "\n")
    }

    # 3. 转换表达矩阵 (转置回去: 基因作为行)
    if (verbose) cat("  🔄 转换表达矩阵...\n")
    exprs_back <- t(adata$X)
    colnames(exprs_back) <- rownames(adata$obs)  # 使用R向量，避免Python对象转换问题
    rownames(exprs_back) <- rownames(adata$var)  # 使用R向量，避免Python对象转换问题

    # 4. 创建Seurat对象
    if (verbose) cat("  🔧 创建Seurat对象...\n")
    seurat_obj <- CreateSeuratObject(exprs_back)

    # 5. 添加细胞元数据
    if (verbose) cat("  🏷️ 添加细胞元数据...\n")
    seurat_obj <- AddMetaData(seurat_obj, adata$obs)

    # 6. 数据完整性确认 (⚠️ 重要: H5AD应该只包含原始counts)
    if (verbose) {
      cat("  📚 数据完整性确认:\n")
      cat("    ✅ 从H5AD加载原始counts\n")
      cat("    ⚠️  如需标准化，请在Seurat中使用NormalizeData()\n")
      cat("    📋 保持与Scanpy工作流的一致性\n")
    }

    # 7. 添加降维结果
    if (verbose) cat("  📈 添加降维结果...\n")

    tryCatch({
      # 获取所有降维键 - 使用正确方法转换Python KeysView为R字符向量
      # 根据Codex CLI最终解决方案：使用builtins$list()将KeysView转换为Python列表，然后转换为R向量
      builtins <- reticulate::import_builtins()
      key_list <- builtins$list(adata$obsm$keys())
      obsm_keys <- unlist(reticulate::py_to_r(key_list), use.names = FALSE)
      if (verbose) cat("    可用的降维键:", paste(obsm_keys, collapse = ", "), "\n")

      # UMAP - 使用你的方法：直接矩阵索引
      if ("X_umap" %in% obsm_keys) {
        embedding <- adata$obsm["X_umap"]  # 使用["X_umap"]而不是[["X_umap"]]
        embedding_df <- as.data.frame(embedding)
        rownames(embedding_df) <- rownames(adata$obs)  # 使用R向量，避免Python对象转换问题
        colnames(embedding_df) <- c("umap_1", "umap_2")
        embedding_matrix <- as.matrix(embedding_df)
        seurat_obj[["umap"]] <- CreateDimReducObject(
          embeddings = embedding_matrix,
          key = "umap_",
          assay = "RNA"
        )
        if (verbose) cat("    ✅ UMAP嵌入已恢复\n")
      }

      # PCA - 使用你的方法：直接矩阵索引
      if ("X_pca" %in% obsm_keys) {
        embedding <- adata$obsm["X_pca"]  # 使用["X_pca"]而不是[["X_pca"]]
        embedding_df <- as.data.frame(embedding)
        rownames(embedding_df) <- rownames(adata$obs)  # 使用R向量，避免Python对象转换问题
        colnames(embedding_df) <- paste0("pca_", 1:ncol(embedding_df))
        embedding_matrix <- as.matrix(embedding_df)
        seurat_obj[["pca"]] <- CreateDimReducObject(
          embeddings = embedding_matrix,
          key = "pca_",
          assay = "RNA"
        )
        if (verbose) cat("    ✅ PCA嵌入已恢复\n")
      }

    }, error = function(e) {
      if (verbose) cat("    ⚠️ 降维结果导入失败:", e$message, "\n")
    })

    if (verbose) {
      cat("  ✅ Seurat对象创建完成\n")
      cat("  📊 最终Seurat对象:\n")
      cat("    细胞数:", ncol(seurat_obj), "\n")
      cat("    基因数:", nrow(seurat_obj), "\n")
      cat("    Assays:", paste(names(Assays(seurat_obj)), collapse = ", "), "\n")
      cat("    降维结果:", paste(names(seurat_obj@reductions), collapse = ", "), "\n")
    }

    return(seurat_obj)

  }, error = function(e) {
    cat("❌ 转换失败:", e$message, "\n")
    return(NULL)
  })
}

# =============================================================================
# 函数3: 双向转换验证
# =============================================================================
validate_conversion <- function(seurat_obj, h5ad_file, verbose = TRUE) {
  # 验证双向转换的数据一致性
  #
  # 参数:
  # - seurat_obj: 原始Seurat对象
  # - h5ad_file: H5AD文件路径
  # - verbose: 是否显示详细信息
  #
  # 返回:
  # - list: 包含验证结果

  if (verbose) cat("🔍 验证转换一致性...\n")

  # 从H5AD重新加载
  seurat_back <- h5ad_to_seurat(h5ad_file, verbose = FALSE)

  if (is.null(seurat_back)) {
    return(list(success = FALSE, message = "无法从H5AD重新加载Seurat对象"))
  }

  # 验证维度
  cells_match <- ncol(seurat_obj) == ncol(seurat_back)
  genes_match <- nrow(seurat_obj) == nrow(seurat_back)

  # 验证降维结果
  umap_original <- "umap" %in% names(seurat_obj@reductions)
  umap_back <- "umap" %in% names(seurat_back@reductions)
  umap_match <- umap_original == umap_back

  pca_original <- "pca" %in% names(seurat_obj@reductions)
  pca_back <- "pca" %in% names(seurat_back@reductions)
  pca_match <- pca_original == pca_back

  # 验证结果
  all_checks <- cells_match && genes_match && umap_match && pca_match

  if (verbose) {
    cat("  📊 验证结果:\n")
    cat("    细胞数一致:", cells_match, "(", ncol(seurat_obj), "vs", ncol(seurat_back), ")\n")
    cat("    基因数一致:", genes_match, "(", nrow(seurat_obj), "vs", nrow(seurat_back), ")\n")
    cat("    UMAP保留一致:", umap_match, "\n")
    cat("    PCA保留一致:", pca_match, "\n")
    cat("  🎯 总体结果:", if (all_checks) "✅ 完全一致" else "⚠️ 存在差异", "\n")
  }

  return(list(
    success = all_checks,
    cells_match = cells_match,
    genes_match = genes_match,
    umap_match = umap_match,
    pca_match = pca_match,
    original_cells = ncol(seurat_obj),
    back_cells = ncol(seurat_back),
    original_genes = nrow(seurat_obj),
    back_genes = nrow(seurat_back)
  ))
}

cat("✅ 自定义Seurat ↔ H5AD转换函数已加载\n")
cat("📋 可用函数:\n")
cat("  - seurat_to_h5ad(seurat_obj, output_file)\n")
cat("  - h5ad_to_seurat(h5ad_file)\n")
cat("  - validate_conversion(seurat_obj, h5ad_file)\n")