#!/usr/bin/env python3
"""
不依赖Seurat包直接查看metadata
"""

import paramiko

def check_metadata_without_seurat():
    """不依赖Seurat包查看metadata"""
    print("🔍 不依赖Seurat包查看RefMerge对象的metadata...")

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

        # 创建不依赖Seurat的R脚本
        r_command = '''
cd /media/zhy/zhydata/ncr && /usr/bin/R --vanilla << 'EOF'
# 不依赖Seurat包查看metadata
cat("🔍 查看RefMerge对象的metadata (不依赖Seurat)\\n")

# 加载对象 (已经成功过了)
load("GSE183852_DCM_Integrated.Robj")

# 获取对象
obj <- RefMerge

cat("\\n📊 === 对象基本信息 ===\\n")
cat("📋 对象名称: RefMerge\\n")
cat("📊 类型:", paste(class(obj), collapse=", "), "\\n")

# 检查slot结构
cat("\\n🔍 === Slot结构 ===\\n")
slots <- slotNames(obj)
for(i in 1:length(slots)) {{
    slot_name <- slots[i]
    cat(sprintf("%2d. %s\\n", i, slot_name))
}}

# 检查assays
cat("\\n🔬 === Assays信息 ===\\n")
if("assays" %in% slotNames(obj)) {{
    assays <- names(obj@assays)
    cat("📊 Assays数量:", length(assays), "\\n")
    cat("📝 Assay名称:", paste(assays, collapse=", "), "\\n")

    for(i in 1:length(assays)) {{
        assay_name <- assays[i]
        assay_obj <- obj@assays[[assay_name]]
        cat("\\n🔹 Assay", i, ":", assay_name, "\\n")
        cat("   类型:", class(assay_obj)[1], "\\n")

        if("counts" %in% slotNames(assay_obj)) {{
            counts <- assay_obj@counts
            cat("   📏 Counts维度:", nrow(counts), "x", ncol(counts), "\\n")
            cat("   📊 数据类型:", class(counts[1,1]), "\\n")
        }}
    }}
}}

# 检查metadata (不依赖Seurat)
cat("\\n📋 === Metadata分析 ===\\n")
if("meta.data" %in% slotNames(obj)) {{
    meta_df <- obj@meta.data
    cat("📏 Metadata维度:", nrow(meta_df), "行 x", ncol(meta_df), "\\n")

    meta_cols <- colnames(meta_df)
    cat("📝 Metadata列数:", length(meta_cols), "\\n")

    cat("\\n📄 === 所有Metadata列名 ===\\n")
    for(i in 1:length(meta_cols)) {{
        col_name <- meta_cols[i]
        cat(sprintf("%3d. %s\\n", i, col_name))
    }}

    # 分析每个列的基本统计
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
                cat("   范围:", round(min(valid_vals), 2), "-", round(max(valid_vals), 2), "\\n")
                cat("   均值:", round(mean(valid_vals), 2), "\\n")
            }}
            cat("   缺失值:", sum(is.na(col_data)), "/", length(col_data), "\\n")
        }} else if(is.character(col_data) || is.factor(col_data)) {{
            unique_vals <- unique(col_data)
            cat("   唯一值数量:", length(unique_vals), "\\n")
            if(length(unique_vals) <= 10) {{
                cat("   唯一值:", paste(unique_vals, collapse=", "), "\\n")
            }} else {{
                cat("   前10个值:", paste(head(unique_vals, 10), collapse=", "), "\\n")
                cat("   ... 还有", length(unique_vals) - 10, "个\\n")
            }}
            cat("   缺失值:", sum(is.na(col_data)), "/", length(col_data), "\\n")
        }}
    }}
}} else {{
    cat("❌ 没有找到meta.data slot\\n")
}}

# 检查其他重要slots
cat("\\n🔍 === 其他重要信息 ===\\n")

if("reductions" %in% slotNames(obj)) {{
    reductions <- names(obj@reductions)
    if(length(reductions) > 0) {{
        cat("🗺️  降维结果:", paste(reductions, collapse=", "), "\\n")
        for(i in 1:length(reductions)) {{
            red_name <- reductions[i]
            red_obj <- obj@reductions[[red_name]]
            if("cell.embeddings" %in% slotNames(red_obj)) {{
                embed_dims <- dim(red_obj@cell.embeddings)
                cat(sprintf("   - %s: %s\\n", red_name, paste(embed_dims, collapse=" x ")))
            }}
        }}
    }}
}}

if("graphs" %in% slotNames(obj)) {{
    graphs <- names(obj@graphs)
    if(length(graphs) > 0) {{
        cat("🕸️  图形信息:", paste(graphs, collapse=", "), "\\n")
    }}
}}

cat("\\n✅ Metadata分析完成!\\n")
EOF
'''

        # 执行R命令
        stdin, stdout, stderr = ssh.exec_command(r_command, timeout=180)

        output = stdout.read().decode()
        error = stderr.read().decode()

        if output:
            print("📊 Metadata分析结果:")
            print(output)
        if error:
            print(f"⚠️  警告信息:")
            print(error)

        ssh.close()

    except Exception as e:
        print(f"❌ 分析失败: {e}")

if __name__ == "__main__":
    check_metadata_without_seurat()