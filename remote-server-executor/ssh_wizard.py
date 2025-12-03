#!/usr/bin/env python3
"""
SSH Wizard - 骚骚版远程服务器执行器
🧙‍♂️ 一键召唤服务器神龙，代码秒飞云端！
"""

import subprocess
import os
import sys
import time
import json
from datetime import datetime

class SSHWizard:
    """SSH巫师 - 专治各种不服的远程执行器"""

    def __init__(self):
        self.server = "10.71.223.11"
        self.port = "2222"
        self.user = "zhy"
        self.password = "55695543zhu"
        self.magic_spells = {
            "python": "python3 -c",
            "r": "Rscript -e",
            "shell": "",
            "upload": "scp -P {port}",
            "download": "scp -P {port}"
        }

    def cast_spell(self, spell_type: str, incantation: str) -> str:
        """施法 - 执行远程命令"""
        if spell_type == "python":
            return f'sshpass -p "{self.password}" ssh -p {self.port} {self.user}@{self.server} "python3 -c \'{incantation}\'"'
        elif spell_type == "r":
            return f'sshpass -p "{self.password}" ssh -p {self.port} {self.user}@{self.server} "Rscript -e \'{incantation}\'"'
        elif spell_type == "shell":
            return f'sshpass -p "{self.password}" ssh -p {self.port} {self.user}@{self.server} "{incantation}"'
        else:
            return "❌ 施法失败：未知咒语类型"

    def teleport_file(self, direction: str, source: str, dest: str) -> str:
        """传送术 - 文件传送"""
        if direction == "upload":
            return f'sshpass -p "{self.password}" scp -P {self.port} "{source}" {self.user}@{self.server}:"{dest}"'
        elif direction == "download":
            return f'sshpass -p "{self.password}" scp -P {self.port} {self.user}@{self.server}:"{source}" "{dest}"'
        else:
            return "❌ 传送失败：方向错误"

    def execute_spell(self, spell: str):
        """执行咒语"""
        try:
            print(f"🧙‍♂️ 正在施法: {spell[:50]}...")
            start_time = time.time()

            result = subprocess.run(spell, shell=True, capture_output=True, text=True, timeout=300)

            execution_time = time.time() - start_time

            if result.returncode == 0:
                print(f"✨ 施法成功！耗时 {execution_time:.2f} 秒")
                if result.stdout.strip():
                    print("📜 施法结果:")
                    print(result.stdout)
            else:
                print(f"💥 施法失败！错误代码: {result.returncode}")
                if result.stderr.strip():
                    print("🔥 错误信息:")
                    print(result.stderr)

            return result.returncode == 0

        except subprocess.TimeoutExpired:
            print("⏰ 施法超时！咒语太强大了...")
            return False
        except Exception as e:
            print(f"🌪️ 施法异常: {e}")
            return False

    def show_magic_menu(self):
        """显示魔法菜单"""
        print("""
🧙‍♂️ SSH巫师魔法菜单 ✨
========================
🐍 python <代码>     - Python咒语
📊 r <代码>          - R语言咒语
🔧 shell <命令>      - Shell咒语
📤 upload <本地> <远程> - 上传传送术
📥 download <远程> <本地> - 下载传送术
📁 ls <路径>         - 透视术
🐍 conda list        - 召唤Conda精灵
🔮 status           - 查看服务器状态
🚪 quit             - 退出魔法世界
        """)

    def conjure_status(self):
        """召唤服务器状态"""
        spells = [
            "echo '🔥 服务器CPU状态:' && top -bn1 | head -5",
            "echo '💾 内存使用情况:' && free -h",
            "echo '💿 磁盘空间:' && df -h | head -5",
            "echo '🐍 Python版本:' && python3 --version",
            "echo '📊 R版本:' && R --version | head -1"
        ]

        print("🔮 召唤服务器状态...")
        for spell in spells:
            cmd = self.cast_spell("shell", spell)
            self.execute_spell(cmd)
            print("-" * 40)

def main():
    """主程序 - 巫师塔"""
    print("🧙‍♂️ SSH巫师已觉醒！准备施展代码魔法...")

    # 检查是否有sshpass
    try:
        subprocess.run(["which", "sshpass"], check=True, capture_output=True)
        print("✅ sshpass神力已就位")
    except subprocess.CalledProcessError:
        print("❌ 缺少sshpass神力，正在召唤...")
        install_cmd = "brew install hudochenkov/sshpass/sshpass" if sys.platform == "darwin" else "sudo apt-get install sshpass"
        print(f"🔮 请执行: {install_cmd}")
        return

    wizard = SSHWizard()

    # 测试连接
    test_spell = wizard.cast_spell("shell", "echo '🎉 SSH巫师连接成功！' && date")
    if not wizard.execute_spell(test_spell):
        print("💀 巫师连接失败，请检查网络或服务器状态")
        return

    print("🌟 巫师已连接到服务器，开始魔法表演！")

    while True:
        try:
            wizard.show_magic_menu()
            user_input = input("\n🪄 输入你的咒语: ").strip()

            if not user_input:
                continue

            if user_input.lower() in ['quit', 'exit', 'q', '🚪']:
                print("👋 巫师下线，魔法世界再见！")
                break

            # 解析咒语
            parts = user_input.split(maxsplit=1)
            command = parts[0].lower()

            if command == "python" and len(parts) > 1:
                code = parts[1]
                spell = wizard.cast_spell("python", code)
                wizard.execute_spell(spell)

            elif command == "r" and len(parts) > 1:
                code = parts[1]
                spell = wizard.cast_spell("r", code)
                wizard.execute_spell(spell)

            elif command == "shell" and len(parts) > 1:
                cmd = parts[1]
                spell = wizard.cast_spell("shell", cmd)
                wizard.execute_spell(spell)

            elif command == "upload" and len(parts) > 1:
                upload_parts = parts[1].split(maxsplit=1)
                if len(upload_parts) == 2:
                    local_file, remote_file = upload_parts
                    spell = wizard.teleport_file("upload", local_file, remote_file)
                    wizard.execute_spell(spell)
                else:
                    print("❌ 传送咒语格式错误！用法: upload <本地文件> <远程路径>")

            elif command == "download" and len(parts) > 1:
                download_parts = parts[1].split(maxsplit=1)
                if len(download_parts) == 2:
                    remote_file, local_file = download_parts
                    spell = wizard.teleport_file("download", remote_file, local_file)
                    wizard.execute_spell(spell)
                else:
                    print("❌ 传送咒语格式错误！用法: download <远程文件> <本地路径>")

            elif command == "ls":
                path = parts[1] if len(parts) > 1 else "."
                spell = wizard.cast_spell("shell", f"ls -la {path}")
                wizard.execute_spell(spell)

            elif command == "conda":
                spell = wizard.cast_spell("shell", "conda env list")
                wizard.execute_spell(spell)

            elif command == "status":
                wizard.conjure_status()

            else:
                print(f"❌ 未知咒语: {command}")
                print("📖 巫师建议：查看魔法菜单学习新咒语")

        except KeyboardInterrupt:
            print("\n👋 巫师被中断，优雅退场...")
            break
        except Exception as e:
            print(f"💥 魔法事故: {e}")

if __name__ == "__main__":
    main()