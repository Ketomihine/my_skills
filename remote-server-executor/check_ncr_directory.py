#!/usr/bin/env python3
"""
检查实际ncr目录的内容
"""

import paramiko

def check_ncr_directory():
    """检查实际ncr目录内容"""
    print("🔍 检查实际ncr目录 /media/zhy/zhydata/ncr ...")

    # 服务器配置
    config = {
        'hostname': '10.71.223.11',
        'port': 2222,
        'username': 'zhy',
        'password': '55695543zhu'
    }

    try:
        # 创建SSH客户端
        ssh = paramiko.SSHClient()
        ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
        ssh.connect(**config)
        print("✅ 连接成功!")

        ncr_path = "/media/zhy/zhydata/ncr"

        # 检查目录是否存在
        print(f"\n📁 检查目录: {ncr_path}")
        stdin, stdout, stderr = ssh.exec_command(f"ls -la '{ncr_path}'")
        output = stdout.read().decode()
        error = stderr.read().decode()

        if error:
            print(f"❌ 错误: {error}")
        else:
            print("📋 目录内容:")
            print(output)

        # 获取目录大小
        print(f"\n📊 目录大小统计:")
        stdin, stdout, stderr = ssh.exec_command(f"du -sh '{ncr_path}'")
        output = stdout.read().decode()
        if output.strip():
            print(f"总大小: {output.strip()}")

        # 获取文件和目录数量
        stdin, stdout, stderr = ssh.exec_command(f"find '{ncr_path}' -type f | wc -l")
        file_count = stdout.read().decode().strip()
        print(f"文件数量: {file_count}")

        stdin, stdout, stderr = ssh.exec_command(f"find '{ncr_path}' -type d | wc -l")
        dir_count = stdout.read().decode().strip()
        print(f"目录数量: {dir_count}")

        # 查看主要文件类型
        print(f"\n📄 主要文件类型:")
        stdin, stdout, stderr = ssh.exec_command(f"find '{ncr_path}' -type f | sed 's/.*\\.//' | sort | uniq -c | sort -nr")
        output = stdout.read().decode()
        if output.strip():
            print(output)

        # 查看R文件和CSV文件
        print(f"\n🔍 R文件和CSV文件:")
        stdin, stdout, stderr = ssh.exec_command(f"find '{ncr_path}' -name '*.Robj' -o -name '*.csv' -o -name '*.R'")
        output = stdout.read().decode()
        if output.strip():
            files = output.strip().split('\n')
            for file in files:
                if file.strip():
                    print(f"  📄 {file}")

                    # 获取文件大小
                    stdin, stdout, stderr = ssh.exec_command(f"ls -lh '{file}'")
                    file_info = stdout.read().decode().strip()
                    if file_info:
                        size = file_info.split()[4]
                        print(f"     大小: {size}")

        ssh.close()
        print("\n🔍 检查完成!")

    except Exception as e:
        print(f"❌ 检查失败: {e}")

if __name__ == "__main__":
    check_ncr_directory()