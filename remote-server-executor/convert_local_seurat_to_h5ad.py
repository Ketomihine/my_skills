#!/usr/bin/env python3
"""
使用远程服务器转换本地Seurat数据为H5AD
"""

import paramiko
import os

def convert_local_seurat_to_h5ad():
    """转换本地Seurat数据为H5AD"""
    print("🔄 使用远程服务器转换Seurat数据为H5AD...")

    config = {
        'hostname': '10.71.223.11',
        'port': 2222,
        'username': 'zhy',
        'password': '55695543zhu'
    }

    local_rds = "/Users/zhy/Desktop/hf_scripts/ncb_data/seurat_hf_normal_v5.rds"
    local_h5ad = "/Users/zhy/Desktop/hf_scripts/ncb_data/seurat_hf_normal_v5.h5ad"
    remote_rds = "/tmp/seurat_hf_normal_v5.rds"
    remote_h5ad = "/tmp/seurat_hf_normal_v5.h5ad"

    try:
        ssh = paramiko.SSHClient()
        ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
        ssh.connect(**config)
        print("✅ 连接成功!")

        # 1. 上传本地RDS文件
        print("📤 上传本地RDS文件到服务器...")
        sftp = ssh.open_sftp()
        sftp.put(local_rds, remote_rds)
        print("✅ 文件上传成功!")

        # 2. 转换脚本
        conversion_script = f'''
cd /tmp && /usr/bin/R --vanilla << 'EOF'
# 加载包
suppressPackageStartupMessages({{
    library("reticulate")
    library("Seurat")
}})

# 设置omicverse环境
use_condaenv("/home/zhy/anaconda3/envs/omicverse", required = TRUE)

# 导入Python模块
sc <- import("scanpy")
ad <- import("anndata")

# 加载Seurat对象
cat("📁 加载Seurat对象...\\\\n")
seurat_obj <- readRDS("{remote_rds}")
cat("✅ 加载成功! 细胞数:", ncol(seurat_obj), "基因数:", nrow(seurat_obj), "\\\\n")

# 显示对象信息
cat("📊 对象信息:\\\\n")
if("assays" %in% slotNames(seurat_obj)) {{
    assays <- names(seurat_obj@assays)
    cat("   Assays:", paste(assays, collapse=", "), "\\\\n")
}}
if("reductions" %in% slotNames(seurat_obj)) {{
    reductions <- names(seurat_obj@reductions)
    cat("   降维结果:", paste(reductions, collapse=", "), "\\\\n")
}}

# 提取表达矩阵
cat("📊 提取表达矩阵...\\\\n")
exprs_matrix <- GetAssayData(seurat_obj, slot = "counts")

# 创建AnnData对象
cat("🏗️ 创建AnnData对象...\\\\n")
adata <- ad$AnnData(X = t(exprs_matrix))

# 添加细胞metadata
cat("📋 添加细胞metadata...\\\\n")
adata$obs <- seurat_obj@meta.data

# 添加基因名
adata$var_names <- rownames(seurat_obj)
adata$obs_names <- colnames(seurat_obj)

# 添加降维结果
if("reductions" %in% slotNames(seurat_obj)) {{
    for(red_name in names(seurat_obj@reductions)) {{
        if(red_name %in% c("pca", "umap", "tsne")) {{
            cat("🗺️ 添加", red_name, "降维结果...\\\\n")
            embeddings <- Embeddings(seurat_obj, reduction = red_name)
            adata$obsm[[paste0("X_", red_name)]] <- embeddings
        }}
    }}
}}

# 保存H5AD文件
cat("💾 保存H5AD文件...\\\\n")
adata$write_h5ad("{remote_h5ad}")
cat("✅ 转换完成!\\\\n")
EOF
'''

        # 3. 执行转换
        print("🚀 执行转换...")
        stdin, stdout, stderr = ssh.exec_command(conversion_script, timeout=600)

        output = stdout.read().decode()
        error = stderr.read().decode()

        if output:
            print("📊 转换结果:")
            print(output)
        if error:
            print("⚠️ 错误信息:")
            print(error)

        # 4. 下载转换后的文件
        if "✅ 转换完成" in output:
            print("📥 下载转换后的H5AD文件...")
            sftp.get(remote_h5ad, local_h5ad)
            print("✅ 文件下载成功!")

            # 检查文件大小
            if os.path.exists(local_h5ad):
                file_size = os.path.getsize(local_h5ad) / (1024*1024)
                print(f"📏 输出文件大小: {file_size:.2f} MB")
            else:
                print("❌ 本地文件不存在")
        else:
            print("❌ 转换失败")

        # 5. 清理临时文件
        print("🧹 清理临时文件...")
        try:
            sftp.remove(remote_rds)
            sftp.remove(remote_h5ad)
        except:
            pass
        sftp.close()
        ssh.close()

    except Exception as e:
        print(f"❌ 转换失败: {e}")

if __name__ == "__main__":
    convert_local_seurat_to_h5ad()