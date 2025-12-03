#!/usr/bin/env python3
"""
检查ncr文件夹的详细内容
"""

import paramiko

def check_ncr_folder():
    """检查ncr文件夹内容"""
    print("🔍 检查ncr文件夹详细内容...")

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

        ncr_path = "/home/zhy/.claude/projects/-media-zhy-zhydata-ncr"

        # 检查文件夹是否存在
        print(f"\n📁 检查文件夹: {ncr_path}")
        stdin, stdout, stderr = ssh.exec_command(f"ls -la '{ncr_path}'")
        output = stdout.read().decode()
        error = stderr.read().decode()

        if error:
            print(f"❌ 错误: {error}")
        else:
            print("📋 文件夹内容:")
            print(output)

        # 获取文件夹大小
        print(f"\n📊 文件夹大小统计:")
        stdin, stdout, stderr = ssh.exec_command(f"du -sh '{ncr_path}'")
        output = stdout.read().decode()
        if output.strip():
            print(f"总大小: {output.strip()}")

        # 获取文件数量统计
        stdin, stdout, stderr = ssh.exec_command(f"find '{ncr_path}' -type f | wc -l")
        file_count = stdout.read().decode().strip()
        print(f"文件数量: {file_count}")

        stdin, stdout, stderr = ssh.exec_command(f"find '{ncr_path}' -type d | wc -l")
        dir_count = stdout.read().decode().strip()
        print(f"文件夹数量: {dir_count}")

        # 查看主要文件类型
        print(f"\n📄 主要文件类型:")
        stdin, stdout, stderr = ssh.exec_command(f"find '{ncr_path}' -type f | sed 's/.*\\.//' | sort | uniq -c | sort -nr | head -10")
        output = stdout.read().decode()
        if output.strip():
            print(output)

        # 查看最近修改的文件
        print(f"\n🕒 最近修改的文件:")
        stdin, stdout, stderr = ssh.exec_command(f"find '{ncr_path}' -type f -exec ls -lt {{}} + | head -10")
        output = stdout.read().decode()
        if output.strip():
            print(output)

        ssh.close()
        print("\n🔍 检查完成!")

    except Exception as e:
        print(f"❌ 检查失败: {e}")

if __name__ == "__main__":
    check_ncr_folder()