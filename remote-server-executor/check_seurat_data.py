#!/usr/bin/env python3
"""
检查Seurat数据基本信息
"""

import paramiko

def check_seurat_data():
    """检查Seurat数据"""
    print("🔍 检查Seurat数据基本信息...")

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

        # 上传文件
        sftp = ssh.open_sftp()
        sftp.put("/Users/zhy/Desktop/hf_scripts/ncb_data/seurat_hf_normal_v5.rds", "/tmp/seurat_hf_normal_v5.rds")
        print("✅ 文件上传成功!")

        # 检查脚本
        check_script = '''
cd /tmp && /usr/bin/R --vanilla << 'EOF'
suppressPackageStartupMessages(library("Seurat"))
obj <- readRDS("/tmp/seurat_hf_normal_v5.rds")
cat("📊 数据信息:\\\\n")
cat("细胞数:", ncol(obj), "\\\\n")
cat("基因数:", nrow(obj), "\\\\n")
cat("Assays:", paste(names(obj@assays), collapse=", "), "\\\\n")
if("meta.data" %in% slotNames(obj)) {
    cat("Metadata列数:", ncol(obj@meta.data), "\\\\n")
    cat("前5列Metadata:", paste(head(colnames(obj@meta.data), 5), collapse=", "), "\\\\n")
}
if("reductions" %in% slotNames(obj)) {
    cat("降维结果:", paste(names(obj@reductions), collapse=", "), "\\\\n")
}
EOF
'''

        # 执行检查
        stdin, stdout, stderr = ssh.exec_command(check_script, timeout=180)

        output = stdout.read().decode()
        error = stderr.read().decode()

        if output:
            print("📊 数据信息:")
            print(output)
        if error:
            print("⚠️ 错误信息:")
            print(error)

        # 清理
        sftp.remove("/tmp/seurat_hf_normal_v5.rds")
        sftp.close()
        ssh.close()

    except Exception as e:
        print(f"❌ 检查失败: {e}")

if __name__ == "__main__":
    check_seurat_data()