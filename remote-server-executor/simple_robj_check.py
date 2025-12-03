#!/usr/bin/env python3
"""
简单检查Robj文件信息
"""

import paramiko

def simple_robj_check():
    """简单检查Robj文件"""
    print("🔍 简单检查Robj文件...")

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

        # 检查所有Robj文件
        print(f"\n📁 检查ncr目录中的Robj文件:")
        stdin, stdout, stderr = ssh.exec_command("ls -lh /media/zhy/zhydata/ncr/*.Robj")
        robj_files = stdout.read().decode()
        if robj_files:
            print(robj_files)

        # 选择最小的文件进行测试
        smallest_robj = "/media/zhy/zhydata/ncr/GSE183852_DCM_Cells.Robj"

        # 简单的R检查脚本
        print(f"\n🧬 检查文件: {smallest_robj}")
        r_code = f'''
# 检查文件是否可以加载
cat("🔍 尝试加载Robj文件...\\n")
tryCatch({{
    load("{smallest_robj}")
    cat("✅ 文件加载成功!\\n")

    # 显示对象信息
    objects <- ls()
    cat("📋 发现对象:", length(objects), "个\\n")

    for(i in 1:length(objects)) {{
        obj_name <- objects[i]
        cat("\\n🔍 对象", i, ":", obj_name, "\\n")
        obj <- get(obj_name)
        cat("📊 类型:", class(obj)[1], "\\n")

        if("Seurat" %in% class(obj)) {{
            cat("🎯 这是一个Seurat对象!\\n")
            cat("📊 细胞数:", ncol(obj), "\\n")
            cat("🧬 基因数:", nrow(obj@assays$RNA@counts), "\\n")
            if("meta.data" %in% slotNames(obj)) {{
                cat("📋 元数据列数:", ncol(obj@meta.data), "\\n")
                meta_cols <- colnames(obj@meta.data)
                cat("📝 前5个元数据列:", paste(head(meta_cols, 5), collapse=", "), "\\n")
            }}
        }}
    }}
}}, error = function(e) {{
    cat("❌ 加载失败:", e$message, "\\n")
}})
'''

        # 创建并执行R脚本
        remote_r_script = "/tmp/simple_robj_check.R"
        sftp = ssh.open_sftp()
        with sftp.file(remote_r_script, 'w') as f:
            f.write(r_code)

        command = f"/usr/bin/R --vanilla {remote_r_script} 2>&1"
        print(f"🚀 执行R检查...")

        stdin, stdout, stderr = ssh.exec_command(command)
        output = stdout.read().decode()

        if output:
            print("📊 检查结果:")
            print(output)

        # 清理
        ssh.exec_command(f"rm -f {remote_r_script}")
        sftp.close()
        ssh.close()

    except Exception as e:
        print(f"❌ 检查失败: {e}")

if __name__ == "__main__":
    simple_robj_check()