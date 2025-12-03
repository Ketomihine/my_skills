#!/usr/bin/env python3
"""
查看ncr文件夹中的jsonl文件内容
"""

import paramiko

def view_ncr_file():
    """查看ncr文件夹中的jsonl文件内容"""
    print("📄 查看ncr文件夹中的jsonl文件...")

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

        file_path = "/home/zhy/.claude/projects/-media-zhy-zhydata-ncr/75618157-f826-4a44-9931-5e1760dc5c31.jsonl"

        # 查看文件前几行
        print(f"\n📋 文件前10行内容:")
        stdin, stdout, stderr = ssh.exec_command(f"head -10 '{file_path}'")
        output = stdout.read().decode()
        error = stderr.read().decode()

        if error:
            print(f"❌ 错误: {error}")
        else:
            print(output)

        # 查看文件行数
        stdin, stdout, stderr = ssh.exec_command(f"wc -l '{file_path}'")
        line_count = stdout.read().decode().strip()
        print(f"📊 文件总行数: {line_count}")

        # 查看文件大小
        stdin, stdout, stderr = ssh.exec_command(f"ls -lh '{file_path}'")
        file_info = stdout.read().decode().strip()
        print(f"📏 文件大小: {file_info.split()[4]}")

        # 查看文件格式
        stdin, stdout, stderr = ssh.exec_command(f"file '{file_path}'")
        file_type = stdout.read().decode().strip()
        print(f"🔍 文件类型: {file_type}")

        ssh.close()
        print("\n📄 查看完成!")

    except Exception as e:
        print(f"❌ 查看失败: {e}")

if __name__ == "__main__":
    view_ncr_file()