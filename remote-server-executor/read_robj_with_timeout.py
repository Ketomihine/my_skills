#!/usr/bin/env python3
"""
读取ncr文件夹中Robj文件的metadata - 长超时版本
"""

import paramiko
import time

def read_robj_with_long_timeout():
    """读取Robj文件的metadata，设置长超时"""
    print("🔍 读取ncr文件夹中Robj文件的metadata (长超时版本)...")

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

        # 选择最小的Robj文件进行测试
        robj_path = "/media/zhy/zhydata/ncr/GSE183852_DCM_Cells.Robj"  # 2.1GB - 相对最小的

        print(f"\n📁 检查文件: {robj_path}")

        # 首先获取文件信息
        stdin, stdout, stderr = ssh.exec_command(f"ls -lh '{robj_path}'")
        file_info = stdout.read().decode()
        if file_info:
            print("📏 文件信息:")
            print(file_info)

        # 创建R脚本，专注于metadata读取
        r_code = f'''
# 设置R环境
options(stringsAsFactors = FALSE)

cat("🚀 开始加载Robj文件...\\n")
start_time <- Sys.time()

# 加载Robj文件
load("{robj_path}")

load_time <- Sys.time()
cat("✅ 文件加载完成! 耗时:", round(as.numeric(difftime(load_time, start_time, units="secs")), 2), "秒\\n")

# 检查环境中的对象
objects <- ls()
cat("📋 发现", length(objects), "个对象\\n")

# 分析每个对象
for(i in 1:length(objects)) {{
    obj_name <- objects[i]
    cat("\\n" + paste(rep("=", 50), collapse="") + "\\n")
    cat("🔍 对象", i, "/", length(objects), ":", obj_name, "\\n")
    cat(paste(rep("=", 50), collapse="") + "\\n")

    obj <- get(obj_name)

    # 基本信息
    cat("📊 类型:", paste(class(obj), collapse=", "), "\\n")
    cat("📏 大小:", format(object.size(obj), units="MB"), "\\n")

    # 如果是Seurat对象
    if(any(c("Seurat", "SeuratObject") %in% class(obj))) {{
        cat("🎯 这是一个Seurat对象!\\n")

        # 细胞和基因信息
        if("RNA" %in% names(obj@assays)) {{
            cat("📊 细胞数:", ncol(obj), "\\n")
            cat("🧬 基因数:", nrow(obj@assays$RNA@counts), "\\n")
        }}

        # Assays信息
        cat("🔬 Assays:", paste(names(obj@assays), collapse=", "), "\\n")

        # Metadata信息
        if("meta.data" %in% slotNames(obj)) {{
            meta_cols <- colnames(obj@meta.data)
            cat("📋 Metadata列数:", length(meta_cols), "\\n")
            cat("📝 Metadata列名:\\n")
            for(j in 1:min(length(meta_cols), 10)) {{
                cat("   -", meta_cols[j], "\\n")
            }}
            if(length(meta_cols) > 10) {{
                cat("   ... 还有", length(meta_cols) - 10, "列\\n")
            }}

            # 显示前几行的metadata示例
            cat("📄 Metadata示例 (前3行, 前5列):\\n")
            if(nrow(obj@meta.data) > 0 && ncol(obj@meta.data) > 0) {{
                print.data.frame(head(obj@meta.data[, 1:min(5, ncol(obj@meta.data))], 3))
            }}
        }}

        # Reductions信息
        if("reductions" %in% slotNames(obj)) {{
            reductions <- names(obj@reductions)
            if(length(reductions) > 0) {{
                cat("🗺️  降维结果:", paste(reductions, collapse=", "), "\\n")
            }}
        }}
    }}

    # 如果是其他类型
    else {{
        if(is.list(obj)) {{
            cat("📋 List长度:", length(obj), "\\n")
            if(length(obj) > 0) {{
                names_list <- names(obj)
                if(!is.null(names_list)) {{
                    cat("📝 元素名:", paste(head(names_list, 10), collapse=", "), "\\n")
                }}
            }}
        }}
        if(is.matrix(obj) || is.data.frame(obj)) {{
            cat("📐 维度:", paste(dim(obj), collapse=" x "), "\\n")
            if(is.data.frame(obj) && ncol(obj) > 0) {{
                cat("📝 列名:", paste(head(colnames(obj), 10), collapse=", "), "\\n")
            }}
        }}
    }}
}}

cat("\\n✅ Metadata分析完成!\\n")
'''

        # 创建临时R脚本
        remote_r_script = "/tmp/read_robj_metadata.R"
        sftp = ssh.open_sftp()
        with sftp.file(remote_r_script, 'w') as f:
            f.write(r_code)
        sftp.close()

        # 执行R脚本，设置长超时 (10分钟)
        print(f"\n🚀 执行R分析 (超时时间: 10分钟)...")
        start_time = time.time()

        try:
            stdin, stdout, stderr = ssh.exec_command(f"/usr/bin/R --vanilla {remote_r_script}", timeout=600)

            # 实时显示输出
            while not stdout.channel.exit_status_ready():
                if stdout.channel.recv_ready():
                    output = stdout.channel.recv(4096).decode()
                    if output:
                        print(output, end='')
                time.sleep(1)

            # 获取剩余输出
            remaining_output = stdout.channel.recv(4096).decode()
            if remaining_output:
                print(remaining_output)

            error_output = stderr.channel.recv_stderr(4096).decode()
            if error_output:
                print(f"⚠️  警告/错误信息:")
                print(error_output)

        except paramiko.SSHException as e:
            print(f"❌ SSH执行超时或异常: {e}")

        execution_time = time.time() - start_time
        print(f"\n⏱️  总执行时间: {execution_time:.1f}秒")

        # 清理临时文件
        try:
            ssh.exec_command(f"rm -f {remote_r_script}")
        except:
            pass

        sftp.close()
        ssh.close()

        print("\n🎉 Metadata读取完成!")

    except Exception as e:
        print(f"❌ 读取失败: {e}")

if __name__ == "__main__":
    read_robj_with_long_timeout()