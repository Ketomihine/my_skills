#!/usr/bin/env python3
"""
简单测试远程服务器连接
"""

import paramiko
import time

def test_ssh_connection():
    """测试SSH连接"""
    print("🔧 测试SSH连接到远程服务器...")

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

        print(f"🔗 连接到 {config['hostname']}:{config['port']}...")
        ssh.connect(**config)
        print("✅ SSH连接成功!")

        # 测试基本命令
        print("\n📋 测试基本命令:")
        stdin, stdout, stderr = ssh.exec_command("echo 'Hello from remote server!' && date")
        output = stdout.read().decode()
        print(output.strip())

        # 测试Python
        print("\n🐍 测试Python:")
        stdin, stdout, stderr = ssh.exec_command("python3 -c \"print('Python works!'); import sys; print(f'Python {sys.version_info.major}.{sys.version_info.minor}')\"")
        output = stdout.read().decode()
        error = stderr.read().decode()
        if error:
            print(f"⚠️  错误: {error}")
        else:
            print(output.strip())

        # 测试conda
        print("\n🐍 测试conda:")
        stdin, stdout, stderr = ssh.exec_command("conda --version")
        output = stdout.read().decode()
        if output:
            print(f"✅ conda可用: {output.strip()}")
        else:
            print("⚠️  conda不可用")

        ssh.close()
        print("\n🎉 测试完成!")

        return True

    except Exception as e:
        print(f"❌ 连接失败: {e}")
        return False

if __name__ == "__main__":
    test_ssh_connection()