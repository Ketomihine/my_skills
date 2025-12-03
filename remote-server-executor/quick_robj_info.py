#!/usr/bin/env python3
"""
快速获取Robj文件基本信息 - 不加载整个文件
"""

import paramiko

def quick_robj_info():
    """快速获取Robj文件基本信息"""
    print("🔍 快速获取Robj文件基本信息...")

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
        print(f"\n📁 ncr目录中的Robj文件:")
        stdin, stdout, stderr = ssh.exec_command("ls -lh /media/zhy/zhydata/ncr/*.Robj")
        robj_files = stdout.read().decode()
        if robj_files:
            print(robj_files)

        # 使用已有metadata_analysis目录中的R脚本来检查
        print(f"\n🧬 使用已有分析脚本检查Robj...")

        # 检查metadata_analysis目录中的脚本
        stdin, stdout, stderr = ssh.exec_command("ls -la /media/zhy/zhydata/ncr/metadata_analysis/*.R")
        scripts = stdout.read().decode()
        if scripts:
            print("📋 可用的分析脚本:")
            print(scripts)

        # 执行一个简单的检查脚本
        r_code = '''
# 快速检查Robj文件头部信息
cat("🔍 检查Robj文件结构...\\n")

# 使用R的load函数但不完全加载
robj_path <- "/media/zhy/zhydata/ncr/GSE183852_DCM_Cells.Robj"

# 检查文件是否存在
if(file.exists(robj_path)) {
    file_info <- file.info(robj_path)
    cat("📏 文件大小:", round(file_info$size / 1024^3, 2), "GB\\n")
    cat("📅 修改时间:", file_info$mtime, "\\n")

    # 尝试读取文件头部信息
    cat("\\n🔍 尝试读取文件头部...\\n")

    # 使用更安全的方式检查
    con <- file(robj_path, "rb")
    header <- readBin(con, "raw", n = 100)
    close(con)

    cat("📄 文件头部 (前100字节):\\n")
    cat(paste(sprintf("%02x", header), collapse = " "), "\\n")

    # 检查是否是有效的Rdata文件
    if(length(header) >= 4) {
        magic_bytes <- header[1:4]
        if(all(magic_bytes == c(0x52, 0x44, 0x58, 0x32))) {
            cat("✅ 这是RDS/Rdata格式文件 (版本2)\\n")
        } else if(all(magic_bytes == c(0x52, 0x44, 0x58, 0x01))) {
            cat("✅ 这是RDS/Rdata格式文件 (版本1)\\n")
        } else {
            cat("⚠️  文件格式可能不是标准Rdata格式\\n")
        }
    }
} else {
    cat("❌ 文件不存在！\\n")
}

cat("\\n✅ 快速检查完成!\\n")
'''

        # 创建并执行快速检查脚本
        remote_r_script = "/tmp/quick_robj_check.R"
        sftp = ssh.open_sftp()
        with sftp.file(remote_r_script, 'w') as f:
            f.write(r_code)

        print(f"\n🚀 执行快速检查...")
        stdin, stdout, stderr = ssh.exec_command(f"/usr/bin/R --vanilla {remote_r_script}", timeout=60)

        output = stdout.read().decode()
        error = stderr.read().decode()

        if output:
            print("📊 检查结果:")
            print(output)
        if error:
            print(f"⚠️  警告信息:")
            print(error)

        # 清理
        try:
            ssh.exec_command(f"rm -f {remote_r_script}")
        except:
            pass

        sftp.close()
        ssh.close()

    except Exception as e:
        print(f"❌ 检查失败: {e}")

if __name__ == "__main__":
    quick_robj_info()