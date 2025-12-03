#!/usr/bin/env python3
"""
在远程服务器上查找ncr文件夹
"""

import paramiko

def find_ncr_folder():
    """查找ncr文件夹"""
    print("🔍 在远程服务器上查找ncr文件夹...")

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

        # 查找ncr文件夹
        print("\n🔍 搜索名为 'ncr' 的文件夹...")

        # 方法1: 在用户主目录查找
        print("\n1️⃣ 在用户主目录查找:")
        stdin, stdout, stderr = ssh.exec_command("find ~ -type d -name '*ncr*' 2>/dev/null")
        output = stdout.read().decode()
        if output.strip():
            print("找到以下ncr相关文件夹:")
            for line in output.strip().split('\n'):
                print(f"  📁 {line}")
        else:
            print("  ❌ 在用户主目录未找到ncr文件夹")

        # 方法2: 在根目录查找（可能需要权限）
        print("\n2️⃣ 在常见目录查找:")
        common_dirs = ['/home', '/opt', '/usr/local', '/tmp', '/var']
        for dir_path in common_dirs:
            try:
                stdin, stdout, stderr = ssh.exec_command(f"find {dir_path} -maxdepth 3 -type d -name '*ncr*' 2>/dev/null")
                output = stdout.read().decode()
                if output.strip():
                    print(f"  📁 在 {dir_path} 中找到:")
                    for line in output.strip().split('\n'):
                        print(f"    {line}")
            except:
                continue

        # 方法3: 使用ls命令检查当前目录
        print("\n3️⃣ 检查当前目录:")
        stdin, stdout, stderr = ssh.exec_command("ls -la | grep -i ncr")
        output = stdout.read().decode()
        if output.strip():
            print("当前目录中的ncr相关文件/文件夹:")
            for line in output.strip().split('\n'):
                print(f"  {line}")
        else:
            print("  ❌ 当前目录没有ncr相关文件")

        # 方法4: 检查是否有软链接
        print("\n4️⃣ 检查软链接:")
        stdin, stdout, stderr = ssh.exec_command("find ~ -type l -name '*ncr*' 2>/dev/null")
        output = stdout.read().decode()
        if output.strip():
            print("找到ncr相关软链接:")
            for line in output.strip().split('\n'):
                print(f"  🔗 {line}")
        else:
            print("  ❌ 未找到ncr相关软链接")

        # 显示用户主目录内容供参考
        print("\n📁 用户主目录内容概览:")
        stdin, stdout, stderr = ssh.exec_command("ls -la ~ | head -20")
        output = stdout.read().decode()
        print(output)

        ssh.close()
        print("\n🔍 搜索完成!")

    except Exception as e:
        print(f"❌ 搜索失败: {e}")

if __name__ == "__main__":
    find_ncr_folder()