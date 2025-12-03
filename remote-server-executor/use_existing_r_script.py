#!/usr/bin/env python3
"""
使用已有的R分析脚本检查Robj文件
"""

import paramiko

def use_existing_script():
    """使用已有的R分析脚本"""
    print("🔍 使用已有的R分析脚本检查Robj文件...")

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

        # 使用最简单的检查脚本
        script_path = "/media/zhy/zhydata/ncr/metadata_analysis/check_robj_info.R"
        robj_path = "/media/zhy/zhydata/ncr/GSE183852_DCM_Cells.Robj"

        # 首先查看脚本内容
        print(f"\n📋 查看分析脚本内容:")
        stdin, stdout, stderr = ssh.exec_command(f"head -20 '{script_path}'")
        script_content = stdout.read().decode()
        if script_content:
            print(script_content)

        # 修改脚本指向正确的Robj文件
        print(f"\n🔧 修改脚本并执行...")

        # 创建修改后的脚本
        modified_r_script = '''
# 快速检查Robj基本信息
robj_path <- "/media/zhy/zhydata/ncr/GSE183852_DCM_Cells.Robj"

cat("🔍 检查文件:", robj_path, "\\n")

# 检查文件信息
if(file.exists(robj_path)) {
    file_info <- file.info(robj_path)
    cat("📏 文件大小:", round(file_info$size / 1024^3, 2), "GB\\n")

    # 尝试加载文件
    cat("🚀 开始加载Robj文件...\\n")

    tryCatch({
        load(robj_path)
        cat("✅ 文件加载成功!\\n")

        # 检查加载的对象
        objects <- ls()
        cat("📋 发现对象:", length(objects), "个\\n")

        for(obj_name in objects) {
            cat("\\n🔍 对象:", obj_name, "\\n")
            obj <- get(obj_name)
            cat("📊 类型:", paste(class(obj), collapse=", "), "\\n")

            if(any(c("Seurat", "SeuratObject") %in% class(obj))) {
                cat("🎯 Seurat对象!\\n")
                if("RNA" %in% names(obj@assays)) {
                    cat("📊 细胞数:", ncol(obj), "\\n")
                    cat("🧬 基因数:", nrow(obj@assays$RNA@counts), "\\n")
                }
                if("meta.data" %in% slotNames(obj)) {
                    meta_cols <- colnames(obj@meta.data)
                    cat("📋 Metadata列:", length(meta_cols), "个\\n")
                    cat("📝 前5列:", paste(head(meta_cols, 5), collapse=", "), "\\n")
                }
            }
        }
    }, error = function(e) {
        cat("❌ 加载失败:", e$message, "\\n")
    })
} else {
    cat("❌ 文件不存在!\\n")
}
'''

        # 创建临时脚本
        remote_temp_script = "/tmp/quick_check.R"
        sftp = ssh.open_sftp()
        with sftp.file(remote_temp_script, 'w') as f:
            f.write(modified_r_script)

        # 执行脚本，设置较长的超时
        print(f"🚀 执行R分析 (超时: 180秒)...")
        stdin, stdout, stderr = ssh.exec_command(f"cd /media/zhy/zhydata/ncr && /usr/bin/R --vanilla {remote_temp_script}", timeout=180)

        # 获取输出
        output = stdout.read().decode()
        error = stderr.read().decode()

        if output:
            print("📊 分析结果:")
            print(output)
        if error:
            print(f"⚠️  错误信息:")
            print(error)

        # 清理
        try:
            ssh.exec_command(f"rm -f {remote_temp_script}")
        except:
            pass

        sftp.close()
        ssh.close()

    except Exception as e:
        print(f"❌ 执行失败: {e}")

if __name__ == "__main__":
    use_existing_script()