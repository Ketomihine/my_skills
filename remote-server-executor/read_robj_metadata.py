#!/usr/bin/env python3
"""
读取ncr文件夹中Robj文件的metadata
"""

import paramiko

def read_robj_metadata():
    """读取Robj文件的metadata"""
    print("🔍 读取ncr文件夹中Robj文件的metadata...")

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

        # 选择一个Robj文件（选择较小的那个）
        robj_path = "/media/zhy/zhydata/ncr/GSE183852_DCM_Cells.Robj"

        # 1. 先检查文件是否存在和大小
        print(f"\n📁 检查文件: {robj_path}")
        stdin, stdout, stderr = ssh.exec_command(f"ls -lh '{robj_path}'")
        file_info = stdout.read().decode()
        if file_info:
            print(file_info)

        # 2. 使用R读取Robj文件的metadata
        print(f"\n🧬 读取Robj metadata...")
        r_code = f'''
# 读取Robj文件
load("{robj_path}")

# 显示全局环境中的对象
cat("📋 Global environment objects:\\n")
print(ls())

# 如果有Seurat对象，显示基本信息
for(obj_name in ls()) {{
    obj <- get(obj_name)
    cat("\\n🔍 Object:", obj_name, "\\n")
    cat("📏 Class:", class(obj), "\\n")

    # 如果是Seurat对象
    if("Seurat" %in% class(obj)) {{
        cat("🎯 Seurat Object Info:\\n")
        cat("  📊 Number of cells:", ncol(obj), "\\n")
        cat("  🧬 Number of features:", nrow(obj@assays$RNA@counts), "\\n")
        cat("  📝 Number of assays:", length(obj@assays), "\\n")
        cat("  🏷️  Assays:", paste(names(obj@assays), collapse=", "), "\\n")
        if("meta.data" %in% slotNames(obj)) {{
            cat("  📋 Metadata columns:", ncol(obj@meta.data), "\\n")
            cat("  📝 Metadata column names:", paste(colnames(obj@meta.data), collapse=", "), "\\n")
        }}
        if("reductions" %in% slotNames(obj)) {{
            cat("  🗺️  Reductions:", paste(names(obj@reductions), collapse=", "), "\\n")
        }}
    }}

    # 如果是其他对象类型
    else {{
        cat("📊 Object size:", object.size(obj), "bytes\\n")
        if(is.list(obj)) {{
            cat("📋 List length:", length(obj), "\\n")
            if(length(obj) > 0) {{
                cat("📝 List elements:", paste(names(obj), collapse=", "), "\\n")
            }}
        }}
        if(is.matrix(obj) || is.data.frame(obj)) {{
            cat("📐 Dimensions:", dim(obj), "\\n")
        }}
    }}
}}

cat("\\n✅ Metadata analysis completed!\\n")
'''

        # 创建临时R脚本
        remote_r_script = "/tmp/read_robj_metadata.R"
        sftp = ssh.open_sftp()
        with sftp.file(remote_r_script, 'w') as f:
            f.write(r_code)

        # 执行R脚本
        command = f"/usr/bin/R --vanilla {remote_r_script}"
        print(f"🚀 执行命令: {command}")

        stdin, stdout, stderr = ssh.exec_command(command)
        output = stdout.read().decode()
        error = stderr.read().decode()

        if output:
            print("✅ R执行成功!")
            print("\n📊 Metadata结果:")
            print(output)
        if error:
            print(f"❌ R执行错误:")
            print(error)

        # 清理临时文件
        ssh.exec_command(f"rm -f {remote_r_script}")
        sftp.close()
        ssh.close()

        print("\n🎉 Metadata读取完成!")

    except Exception as e:
        print(f"❌ 读取失败: {e}")

if __name__ == "__main__":
    read_robj_metadata()