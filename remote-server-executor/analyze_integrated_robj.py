#!/usr/bin/env python3
"""
专门分析GSE183852_DCM_Integrated.Robj文件
"""

import paramiko
import time

def analyze_integrated_robj():
    """分析集成Robj文件"""
    print("🔍 分析GSE183852_DCM_Integrated.Robj文件...")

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

        # 目标文件
        robj_path = "/media/zhy/zhydata/ncr/GSE183852_DCM_Integrated.Robj"

        # 首先检查文件信息
        print(f"\n📁 检查文件: {robj_path}")
        stdin, stdout, stderr = ssh.exec_command(f"ls -lh '{robj_path}'")
        file_info = stdout.read().decode()
        if file_info:
            print("📏 文件信息:")
            print(file_info)

        # 检查服务器内存状态
        print(f"\n💾 检查服务器内存状态:")
        stdin, stdout, stderr = ssh.exec_command("free -h")
        memory_info = stdout.read().decode()
        if memory_info:
            print(memory_info)

        # 创建专门的分析R脚本
        r_code = f'''
# 专门分析GSE183852_DCM_Integrated.Robj
options(stringsAsFactors = FALSE, warn = -1)

cat("🚀 开始分析GSE183852_DCM_Integrated.Robj (12GB文件)\\n")
start_time <- Sys.time()

# 检查文件
robj_path <- "{robj_path}"
if(!file.exists(robj_path)) {{
    stop("❌ 文件不存在!")
}}

# 获取文件大小
file_size <- file.size(robj_path) / 1024^3
cat("📏 文件大小:", round(file_size, 2), "GB\\n")

# 加载文件 (这可能需要几分钟)
cat("🔄 正在加载Robj文件，请耐心等待...\\n")

tryCatch({{
    load(robj_path)
    load_time <- Sys.time()
    cat("✅ 文件加载成功! 耗时:", round(as.numeric(difftime(load_time, start_time, units="secs")), 2), "秒\\n")

    # 分析所有对象
    objects <- ls()
    cat("\\n📋 发现", length(objects), "个对象:\\n")

    for(i in 1:length(objects)) {{
        obj_name <- objects[i]
        cat("\\n" + paste(rep("=", 60), collapse="") + "\\n")
        cat("🔍 对象", i, "/", length(objects), ":", obj_name, "\\n")
        cat(paste(rep("=", 60), collapse="") + "\\n")

        obj <- get(obj_name)

        # 基本信息
        cat("📊 类型:", paste(class(obj), collapse=", "), "\\n")
        cat("📏 大小:", format(object.size(obj), units="MB"), "\\n")

        # 详细分析Seurat对象
        if(any(c("Seurat", "SeuratObject") %in% class(obj))) {{
            cat("🎯 === SEURAT对象详细分析 ===\\n")

            # 基本统计
            if("RNA" %in% names(obj@assays)) {{
                cat("📊 细胞数:", ncol(obj), "\\n")
                cat("🧬 基因数:", nrow(obj@assays$RNA@counts), "\\n")
            }}

            # Assays信息
            cat("🔬 Assays:", paste(names(obj@assays), collapse=", "), "\\n")

            # Metadata详细分析
            if("meta.data" %in% slotNames(obj)) {{
                meta_df <- obj@meta.data
                cat("📋 === METADATA分析 ===\\n")
                cat("📝 Metadata维度:", nrow(meta_df), "行 x", ncol(meta_df), "列\\n")

                # 显示所有metadata列名
                meta_cols <- colnames(meta_df)
                cat("📄 所有Metadata列名 (", length(meta_cols), "个):\\n")
                for(j in 1:length(meta_cols)) {{
                    cat(sprintf("  %2d. %s\\n", j, meta_cols[j]))
                }}

                # 分析每个metadata列
                cat("\\n📊 === METADATA列详细分析 ===\\n")
                for(col_name in meta_cols) {{
                    col_data <- meta_df[[col_name]]
                    cat("\\n🔹 列:", col_name, "\\n")
                    cat("   类型:", class(col_data)[1], "\\n")

                    if(is.numeric(col_data)) {{
                        cat("   范围:", round(min(col_data, na.rm=TRUE), 2), "-", round(max(col_data, na.rm=TRUE), 2), "\\n")
                        cat("   均值:", round(mean(col_data, na.rm=TRUE), 2), "\\n")
                    }} else if(is.character(col_data) || is.factor(col_data)) {{
                        unique_vals <- unique(col_data)
                        cat("   唯一值数量:", length(unique_vals), "\\n")
                        if(length(unique_vals) <= 10) {{
                            cat("   唯一值:", paste(unique_vals, collapse=", "), "\\n")
                        }} else {{
                            cat("   前5个值:", paste(head(unique_vals, 5), collapse=", "), "\\n")
                        }}
                    }}
                    cat("   缺失值:", sum(is.na(col_data)), "/", length(col_data), "\\n")
                }}
            }}

            # Reductions信息
            if("reductions" %in% slotNames(obj)) {{
                reductions <- names(obj@reductions)
                if(length(reductions) > 0) {{
                    cat("🗺️  降维结果:", paste(reductions, collapse=", "), "\\n")
                    for(red_name in reductions) {{
                        red_obj <- obj@reductions[[red_name]]
                        cat("   -", red_name, ":", paste(dim(red_obj@cell.embeddings), collapse=" x "), "\\n")
                    }}
                }}
            }}

            # 图形信息
            if("graphs" %in% slotNames(obj)) {{
                graphs <- names(obj@graphs)
                if(length(graphs) > 0) {{
                    cat("🕸️  图形信息:", paste(graphs, collapse=", "), "\\n")
                }}
            }}
        }}

        # 如果是其他类型对象
        else {{
            if(is.list(obj)) {{
                cat("📋 List长度:", length(obj), "\\n")
                if(length(obj) > 0) {{
                    elem_names <- names(obj)
                    if(!is.null(elem_names)) {{
                        cat("📝 元素名:", paste(head(elem_names, 10), collapse=", "), "\\n")
                    }}
                }}
            }}
            if(is.matrix(obj) || is.data.frame(obj)) {{
                cat("📐 维度:", paste(dim(obj), collapse=" x "), "\\n")
            }}
        }}
    }}

    cat("\\n\\n🎉 === 分析完成! ===\\n")
    total_time <- Sys.time()
    cat("⏱️  总耗时:", round(as.numeric(difftime(total_time, start_time, units="secs")), 2), "秒\\n")

}}, error = function(e) {{
    cat("❌ 分析失败:", e$message, "\\n")
    cat("💡 建议: 检查服务器内存是否足够，或尝试分析更小的文件\\n")
}})
'''

        # 创建R脚本文件
        remote_r_script = "/tmp/analyze_integrated_robj.R"
        sftp = ssh.open_sftp()
        with sftp.file(remote_r_script, 'w') as f:
            f.write(r_code)

        # 执行R分析 - 设置10分钟超时
        print(f"\n🚀 开始执行R分析 (超时时间: 10分钟)...")
        print("⏳ 这将需要几分钟时间加载12GB文件，请耐心等待...")

        try:
            stdin, stdout, stderr = ssh.exec_command(
                f"cd /media/zhy/zhydata/ncr && /usr/bin/R --vanilla {remote_r_script}",
                timeout=600
            )

            # 实时显示输出
            output_lines = []
            while not stdout.channel.exit_status_ready():
                if stdout.channel.recv_ready():
                    line = stdout.channel.recv(4096).decode()
                    if line:
                        print(line, end='')
                        output_lines.append(line)
                time.sleep(2)

            # 获取剩余输出
            remaining_output = stdout.channel.recv(4096).decode()
            if remaining_output:
                print(remaining_output)
                output_lines.append(remaining_output)

            # 获取错误信息
            error_output = stderr.channel.recv_stderr(4096).decode()
            if error_output:
                print(f"\n⚠️  警告/错误信息:")
                print(error_output)

        except paramiko.SSHException as e:
            print(f"\n❌ SSH执行异常: {e}")

        # 清理
        try:
            ssh.exec_command(f"rm -f {remote_r_script}")
        except:
            pass

        sftp.close()
        ssh.close()

        print(f"\n🎉 GSE183852_DCM_Integrated.Robj分析完成!")

    except Exception as e:
        print(f"❌ 分析失败: {e}")

if __name__ == "__main__":
    analyze_integrated_robj()