#!/usr/bin/env python3
"""
Remote Server Executor 安装脚本
"""

import subprocess
import sys
import os

def install_dependencies():
    """安装依赖包"""
    print("📦 安装依赖包...")

    try:
        # 安装paramiko
        subprocess.check_call([sys.executable, "-m", "pip", "install", "paramiko"])
        print("✅ paramiko 安装成功")
    except subprocess.CalledProcessError as e:
        print(f"❌ 安装失败: {e}")
        return False

    return True

def create_desktop_shortcut():
    """创建桌面快捷方式 (macOS)"""
    try:
        desktop_path = os.path.expanduser("~/Desktop")
        script_path = os.path.join(os.path.dirname(__file__), "remote-server-executor.py")

        # 创建shell脚本
        launcher_path = os.path.join(desktop_path, "RemoteServerExec")
        with open(launcher_path, 'w') as f:
            f.write(f"""#!/bin/bash
cd "{os.path.dirname(__file__)}"
python3 "{script_path}"
""")

        # 设置执行权限
        os.chmod(launcher_path, 0o755)
        print(f"✅ 桌面快捷方式已创建: {launcher_path}")

    except Exception as e:
        print(f"⚠️  创建桌面快捷方式失败: {e}")

def main():
    """主安装流程"""
    print("🚀 Remote Server Executor 安装程序")
    print("="*50)

    # 检查Python版本
    if sys.version_info < (3, 7):
        print("❌ 需要Python 3.7或更高版本")
        return

    print(f"✅ Python版本: {sys.version}")

    # 安装依赖
    if not install_dependencies():
        print("❌ 安装失败，请手动安装依赖")
        return

    # 创建桌面快捷方式
    create_desktop_shortcut()

    print("\n" + "="*50)
    print("✅ 安装完成!")
    print("\n使用方法:")
    print("1. 直接运行: python3 remote-server-executor.py")
    print("2. 或使用桌面快捷方式: RemoteServerExec")
    print("\n功能说明:")
    print("  - 连接远程服务器 10.71.223.11:2222")
    print("  - 执行Python、R、Shell代码")
    print("  - 上传/下载文件")
    print("  - 管理conda环境")
    print("\n⚠️  安全提醒:")
    print("  - 此工具包含服务器凭据")
    print("  - 请勿分享给他人")
    print("  - 定期更新密码")

if __name__ == "__main__":
    main()