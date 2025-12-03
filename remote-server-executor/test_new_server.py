#!/usr/bin/env python3
"""
测试新服务器连接
"""

import sys
import os
sys.path.append(os.path.dirname(__file__))

from remote_server_executor import RemoteServerExecutor

def test_new_server():
    """测试新服务器连接"""
    executor = RemoteServerExecutor()

    print("🔧 测试新服务器连接...")
    print(f"服务器信息: {executor.server_config['hostname']}:{executor.server_config['port']}")
    print(f"用户名: {executor.server_config['username']}")

    if executor.connect():
        try:
            # 测试基本命令
            print("\n1️⃣ 测试基本Shell命令:")
            output, error, exit_code = executor.execute_command("echo 'Hello from new server!' && date")
            if exit_code == 0:
                print("✅ Shell命令执行成功")
                print(f"输出: {output.strip()}")
            else:
                print(f"❌ Shell命令失败: {error}")

            # 测试当前目录
            print("\n2️⃣ 测试当前目录:")
            output, error, exit_code = executor.execute_command("pwd")
            if exit_code == 0:
                print("✅ 当前目录:")
                print(f"  {output.strip()}")
            else:
                print(f"❌ 获取目录失败: {error}")

            # 测试系统信息
            print("\n3️⃣ 测试系统信息:")
            output, error, exit_code = executor.execute_command("uname -a")
            if exit_code == 0:
                print("✅ 系统信息:")
                print(f"  {output.strip()}")
            else:
                print(f"❌ 获取系统信息失败: {error}")

            print("\n🎉 新服务器连接测试完成!")

        except Exception as e:
            print(f"❌ 测试过程中出错: {e}")

        finally:
            executor.disconnect()
    else:
        print("❌ 无法连接到新服务器")

if __name__ == "__main__":
    test_new_server()