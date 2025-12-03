#!/usr/bin/env python3
"""
简单检查GSE183852_DCM_Integrated.Robj
"""

import paramiko

def simple_integrated_check():
    """简单检查集成文件"""
    print("🔍 简单检查GSE183852_DCM_Integrated.Robj...")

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

        # 使用已有的分析脚本
        script_path = "/media/zhy/zhydata/ncr/metadata_analysis/read_robj_detailed.R"
        robj_path = "/media/zhy/zhydata/ncr/GSE183852_DCM_Integrated.Robj"

        # 查看脚本内容以了解它做什么
        print(f"\n📋 查看已有分析脚本:")
        stdin, stdout, stderr = ssh.exec_command(f"head -10 '{script_path}'")
        script_head = stdout.read().decode()
        if script_head:
            print(script_head)

        # 创建一个简化的检查脚本
        simple_r_script = f'''
# 快速检查Integrated.Robj
cat("🔍 检查GSE183852_DCM_Integrated.Robj (12GB)\\n")

# 检查文件基本信息
file_info <- file.info("{robj_path}")
cat("📏 文件大小:", round(file_info$size / 1024^3, 2), "GB\\n")
cat("📅 修改时间:", as.character(file_info$mtime), "\\n")

# 尝试只加载对象名而不完全加载
cat("\\n🔄 尝试获取对象信息...\\n")

# 使用更安全的方式
tryCatch({{
    # 设置环境
    options(error = function(e) {{
        cat("❌ R错误:", e$message, "\\n")
        quit(status=1)
    }})

    # 尝试加载
    load("{robj_path}")
    cat("✅ 文件加载成功!\\n")

    # 获取对象列表
    objects <- ls()
    cat("📋 发现对象:", length(objects), "个\\n")

    for(i in 1:length(objects)) {{
        obj_name <- objects[i]
        cat("\\n🔍 对象", i, ":", obj_name, "\\n")

        # 获取对象基本信息而不完全加载
        obj <- get(obj_name)
        cat("📊 类型:", paste(class(obj), collapse=", "), "\\n")
        cat("📏 大小:", format(object.size(obj), units="MB"), "\\n")

        # 如果是Seurat对象，获取基本信息
        if(any(c("Seurat", "SeuratObject") %in% class(obj))) {{
            cat("🎯 Seurat对象!\\n")

            # 快速获取基本统计
            if("RNA" %in% names(obj@assays)) {{
                n_cells <- ncol(obj)
                n_genes <- nrow(obj@assays$RNA@counts)
                cat("📊 细胞数:", n_cells, "\\n")
                cat("🧬 基因数:", n_genes, "\\n")

                # 快速检查metadata
                if("meta.data" %in% slotNames(obj)) {{
                    meta_cols <- colnames(obj@meta.data)
                    cat("📋 Metadata列数:", length(meta_cols), "\\n")
                    cat("📝 前10个metadata列:\\n")
                    for(j in 1:min(length(meta_cols), 10)) {{
                        cat(sprintf("   %2d. %s\\n", j, meta_cols[j]))
                    }}
                    if(length(meta_cols) > 10) {{
                        cat("   ... 还有", length(meta_cols) - 10, "列\\n")
                    }}
                }}
            }}
        }}
    }}

    cat("\\n✅ 检查完成!\\n")

}}, error = function(e) {{
    cat("❌ 加载失败:", e$message, "\\n")
    cat("💡 建议: 12GB文件可能需要更多内存或时间\\n")
}})
'''

        # 创建临时脚本
        remote_script = "/tmp/simple_integrated_check.R"
        sftp = ssh.open_sftp()
        with sftp.file(remote_script, 'w') as f:
            f.write(simple_r_script)

        # 执行脚本
        print(f"\n🚀 执行简化检查 (3分钟超时)...")
        stdin, stdout, stderr = ssh.exec_command(
            f"cd /media/zhy/zhydata/ncr && /usr/bin/R --vanilla {remote_script}",
            timeout=180
        )

        output = stdout.read().decode()
        error = stderr.read().decode()

        if output:
            print("📊 检查结果:")
            print(output)
        if error:
            print(f"⚠️  错误信息:")
            print(error)

        # 清理
        try:
            ssh.exec_command(f"rm -f {remote_script}")
        except:
            pass

        sftp.close()
        ssh.close()

    except Exception as e:
        print(f"❌ 检查失败: {e}")

if __name__ == "__main__":
    simple_integrated_check()