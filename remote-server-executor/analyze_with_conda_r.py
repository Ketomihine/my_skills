#!/usr/bin/env python3
"""
使用conda环境中的R分析Robj文件
"""

import paramiko

def analyze_with_conda_r():
    """使用conda环境中的R分析Robj"""
    print("🔍 使用conda环境中的R分析GSE183852_DCM_Integrated.Robj...")

    config = {
        'hostname': '10.71.223.11',
        'port': 2222,
        'username': 'zhy',
        'password': '55695543zhu'
    }

    try:
        ssh = paramiko.SSHClient()
        ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
        ssh.connect(**config)
        print("✅ 连接成功!")

        # 使用conda环境中的R
        r_command = '''
cd /media/zhy/zhydata/ncr && conda activate base && /home/zhy/anaconda3/envs/base/bin/R --vanilla << 'EOF'
# 使用conda环境的R分析Seurat对象
cat("🔍 使用conda环境R分析RefMerge对象\\n")

# 加载Seurat包
suppressPackageStartupMessages({
    library(Seurat)
    library(SeuratObject)
})

cat("✅ Seurat包加载成功!\\n")

# 加载Robj文件
cat("🔄 正在加载12GB的Robj文件...\\n")
load("GSE183852_DCM_Integrated.Robj")
cat("✅ Robj文件加载成功!\\n")

# 获取对象
obj <- RefMerge

cat("\\n📊 === 对象基本信息 ===\\n")
cat("📋 对象名称: RefMerge\\n")
cat("📊 类型:", paste(class(obj), collapse=", "), "\\n")

# 检查assays
cat("\\n🔬 === Assays信息 ===\\n")
if("assays" %in% slotNames(obj)) {{
    assays <- names(obj@assays)
    cat("📊 Assays数量:", length(assays), "\\n")
    cat("📝 Assay名称:", paste(assays, collapse=", "), "\\n")

    # 检查RNA assay
    if("RNA" %in% names(obj@assays)) {{
        rna_assay <- obj@assays[["RNA"]]
        cat("\\n🔹 RNA Assay详情:\\n")
        cat("   📏 Counts维度:", nrow(rna_assay@counts), "x", ncol(rna_assay@counts), "\\n")
        cat("   📊 数据类型:", class(rna_assay@counts[1,1]), "\\n")
        cat("   🧬 基因数:", nrow(rna_assay@counts), "\\n")
        cat("   📊 细胞数:", ncol(rna_assay@counts), "\\n")
    }}
}}

# 检查metadata
cat("\\n📋 === Metadata详细分析 ===\\n")
if("meta.data" %in% slotNames(obj)) {{
    meta_df <- obj@meta.data
    cat("📏 Metadata维度:", nrow(meta_df), "行 x", ncol(meta_df), "\\n")

    meta_cols <- colnames(meta_df)
    cat("📝 Metadata列数:", length(meta_cols), "\\n")

    cat("\\n📄 === 所有Metadata列名 (", length(meta_cols), "个) ===\\n")
    for(i in 1:length(meta_cols)) {{
        col_name <- meta_cols[i]
        cat(sprintf("%3d. %s\\n", i, col_name))
    }}

    # 分析每个metadata列
    cat("\\n📊 === Metadata列详细分析 ===\\n")
    for(i in 1:length(meta_cols)) {{
        col_name <- meta_cols[i]
        col_data <- meta_df[[col_name]]

        cat("\\n🔹 列", i, ":", col_name, "\\n")
        cat("   类型:", class(col_data)[1], "\\n")
        cat("   长度:", length(col_data), "\\n")

        if(is.numeric(col_data)) {{
            valid_vals <- col_data[!is.na(col_data)]
            if(length(valid_vals) > 0) {{
                cat("   📈 范围:", round(min(valid_vals), 2), "-", round(max(valid_vals), 2), "\\n")
                cat("   📊 均值:", round(mean(valid_vals), 2), "\\n")
                cat("   📏 中位数:", round(median(valid_vals), 2), "\\n")
            }}
            cat("   ❌ 缺失值:", sum(is.na(col_data)), "/", length(col_data), " (", round(mean(is.na(col_data))*100, 1), "%)\\n")
        }} else if(is.character(col_data)) {{
            unique_vals <- unique(col_data)
            cat("   📊 唯一值数量:", length(unique_vals), "\\n")
            if(length(unique_vals) <= 10) {{
                cat("   📝 值:", paste(unique_vals, collapse=", "), "\\n")
            }} else {{
                cat("   📝 前10个值:", paste(head(unique_vals, 10), collapse=", "), "\\n")
                cat("   📊 ... 还有", length(unique_vals) - 10, "个\\n")
            }}
            cat("   ❌ 缺失值:", sum(is.na(col_data)), "/", length(col_data), " (", round(mean(is.na(col_data))*100, 1), "%)\\n")
        }} else if(is.factor(col_data)) {{
            levels <- levels(col_data)
            cat("   📊 因子水平:", length(levels), "\\n")
            cat("   📝 水平:", paste(head(levels, 10), collapse=", "), "\\n")
            if(length(levels) > 10) {{
                cat("   📊 ... 还有", length(levels) - 10, "个\\n")
            }}
            cat("   ❌ 缺失值:", sum(is.na(col_data)), "/", length(col_data), " (", round(mean(is.na(col_data))*100, 1), "%)\\n")
        }}
    }}
}} else {{
    cat("❌ 没有找到meta.data slot\\n")
}}

# 检查reductions
cat("\\n🗺️ === 降维结果分析 ===\\n")
if("reductions" %in% slotNames(obj)) {{
    reductions <- names(obj@reduductions)
    if(length(reductions) > 0) {{
        cat("📊 降维数量:", length(reductions), "\\n")
        cat("📝 降维名称:", paste(reductions, collapse=", "), "\\n")

        for(i in 1:length(reductions)) {{
            red_name <- reductions[i]
            red_obj <- obj@reductions[[red_name]]
            cat("\\n🔹", red_name, ":\\n")

            if("cell.embeddings" %in% slotNames(red_obj)) {{
                embed_dims <- dim(red_obj@cell.embeddings)
                cat("   📏 嵌入维度:", paste(embed_dims, collapse=" x "), "\\n")
                cat("   📊 数据类型:", class(red_obj@cell.embeddings)[1], "\\n")
            }}

            if("key" %in% slotNames(red_obj)) {{
                key <- red_obj@key
                cat("   🔑 Key维度:", paste(dim(key), collapse=" x "), "\\n")
            }}

            if("params" %in% slotNames(red_obj)) {{
                params <- red_obj@params
                cat("   ⚙️ 参数数量:", length(params), "\\n")
            }}
        }}
    }}
}}

# 检查graphs
cat("\\n🕸️ === 图形信息 ===\\n")
if("graphs" %in% slotNames(obj)) {{
    graphs <- names(obj@graphs)
    if(length(graphs) > 0) {{
        cat("📊 图形数量:", length(graphs), "\\n")
        cat("📝 图形名称:", paste(graphs, collapse=", "), "\\n")
    }}
}}

# 检查其他重要信息
cat("\\n🎯 === 其他重要信息 ===\\n")
cat("📏 对象大小:", format(object.size(obj), units="GB"), "\\n")

if("active.ident" %in% slotNames(obj)) {{
    active_id <- obj@active.ident
    cat("🏷️  活跃身份:", active_id, "\\n")
}}

if("identities" %in% slotNames(obj)) {{
    idents <- obj@identities
    cat("🏷️  身份维度:", paste(dim(idents), collapse=" x "), "\\n")
}}

cat("\\n\\n✅ 完整的Seurat对象分析完成!\\n")
cat("🎉 GSE183852_DCM_Integrated.Robj 分析成功!\\n")
EOF
'''

        # 执行R命令
        print(f"\n🚀 使用conda环境R执行分析 (5分钟超时)...")
        stdin, stdout, stderr = ssh.exec_command(r_command, timeout=300)

        output = stdout.read().decode()
        error = stderr.read().decode()

        if output:
            print("📊 完整分析结果:")
            print(output)
        if error:
            print(f"⚠️  错误信息:")
            print(error)

        ssh.close()

    except Exception as e:
        print(f"❌ 分析失败: {e}")

if __name__ == "__main__":
    analyze_with_conda_r()