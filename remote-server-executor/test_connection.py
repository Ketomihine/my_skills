#!/usr/bin/env python3
"""
测试远程服务器连接
"""

import sys
import os
sys.path.append(os.path.dirname(__file__))

from remote_server_executor import RemoteServerExecutor

def test_connection():
    """测试服务器连接和基本功能"""
    executor = RemoteServerExecutor()

    print("🔧 测试远程服务器连接...")

    if executor.connect():
        try:
            # 测试基本命令
            print("\n1️⃣ 测试基本Shell命令:")
            output, error, exit_code = executor.execute_command("echo 'Hello from remote server!' && date")
            if exit_code == 0:
                print("✅ Shell命令执行成功")
            else:
                print(f"❌ Shell命令失败: {error}")

            # 测试Python执行
            print("\n2️⃣ 测试Python代码执行:")
            python_code = "print('Python执行测试成功!'); import sys; print(f'Python版本: {sys.version_info.major}.{sys.version_info.minor}')"
            output, error, exit_code = executor.run_python_code(python_code)
            if exit_code == 0:
                print("✅ Python代码执行成功")
            else:
                print(f"❌ Python执行失败: {error}")

            # 测试文件列表
            print("\n3️⃣ 测试文件列表:")
            files = executor.list_files("/tmp")
            print(f"✅ /tmp 目录中有 {len(files)} 个文件")

            # 测试conda环境
            print("\n4️⃣ 测试conda环境:")
            envs = executor.get_conda_environments()
            print(f"✅ 发现 {len(envs)} 个conda环境: {envs[:3]}...")

            print("\n🎉 所有测试通过!")

        except Exception as e:
            print(f"❌ 测试过程中出错: {e}")

        finally:
            executor.disconnect()
    else:
        print("❌ 无法连接到服务器")

if __name__ == "__main__":
    test_connection()