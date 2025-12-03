#!/usr/bin/env python3
"""
Remote Server Executor - 个人技能
通过SSH连接到远程服务器执行代码
"""

import paramiko
import os
import sys
import time
from typing import Optional, Dict, List, Tuple
import tempfile
import json

class RemoteServerExecutor:
    """远程服务器执行器"""

    def __init__(self):
        self.server_config = {
            'hostname': '10.71.223.201',
            'port': 42022,
            'username': 'lab_zhy',
            'password': '55695543zhu'
        }
        self.ssh_client = None
        self.sftp_client = None

    def connect(self) -> bool:
        """连接到远程服务器"""
        try:
            self.ssh_client = paramiko.SSHClient()
            self.ssh_client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
            self.ssh_client.connect(**self.server_config)
            self.sftp_client = self.ssh_client.open_sftp()
            print(f"✅ 成功连接到服务器 {self.server_config['hostname']}:{self.server_config['port']}")
            return True
        except Exception as e:
            print(f"❌ 连接失败: {e}")
            return False

    def disconnect(self):
        """断开连接"""
        if self.sftp_client:
            self.sftp_client.close()
        if self.ssh_client:
            self.ssh_client.close()
        print("🔌 已断开服务器连接")

    def execute_command(self, command: str, timeout: int = 300) -> Tuple[str, str, int]:
        """执行命令并返回输出"""
        try:
            print(f"🔄 执行命令: {command}")
            stdin, stdout, stderr = self.ssh_client.exec_command(command, timeout=timeout)

            # 实时输出
            output_lines = []
            error_lines = []

            while True:
                if stdout.channel.recv_ready():
                    line = stdout.channel.recv(1024).decode()
                    if line:
                        print(line.rstrip())
                        output_lines.append(line)
                if stderr.channel.recv_stderr_ready():
                    line = stderr.channel.recv_stderr(1024).decode()
                    if line:
                        print(f"⚠️  {line.rstrip()}")
                        error_lines.append(line)
                if stdout.channel.exit_status_ready():
                    break

            exit_code = stdout.channel.recv_exit_status()
            output = ''.join(output_lines)
            error = ''.join(error_lines)

            return output, error, exit_code

        except Exception as e:
            error_msg = f"命令执行出错: {e}"
            print(f"❌ {error_msg}")
            return "", error_msg, 1

    def upload_file(self, local_path: str, remote_path: str) -> bool:
        """上传文件到服务器"""
        try:
            print(f"📤 上传文件: {local_path} -> {remote_path}")
            self.sftp_client.put(local_path, remote_path)
            print(f"✅ 文件上传成功")
            return True
        except Exception as e:
            print(f"❌ 文件上传失败: {e}")
            return False

    def download_file(self, remote_path: str, local_path: str) -> bool:
        """从服务器下载文件"""
        try:
            print(f"📥 下载文件: {remote_path} -> {local_path}")
            self.sftp_client.get(remote_path, local_path)
            print(f"✅ 文件下载成功")
            return True
        except Exception as e:
            print(f"❌ 文件下载失败: {e}")
            return False

    def run_python_code(self, code: str, python_executable: str = "python3") -> Tuple[str, str, int]:
        """运行Python代码"""
        with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False) as f:
            f.write(code)
            temp_file = f.name

        try:
            remote_temp_file = f"/tmp/temp_script_{int(time.time())}.py"
            self.upload_file(temp_file, remote_temp_file)

            command = f"{python_executable} {remote_temp_file}"
            return self.execute_command(command)

        finally:
            # 清理临时文件
            try:
                os.unlink(temp_file)
                self.execute_command(f"rm -f {remote_temp_file}")
            except:
                pass

    def run_r_code(self, code: str, r_executable: str = "/usr/bin/R") -> Tuple[str, str, int]:
        """运行R代码"""
        with tempfile.NamedTemporaryFile(mode='w', suffix='.R', delete=False) as f:
            f.write(code)
            temp_file = f.name

        try:
            remote_temp_file = f"/tmp/temp_script_{int(time.time())}.R"
            self.upload_file(temp_file, remote_temp_file)

            command = f"{r_executable} --vanilla {remote_temp_file}"
            return self.execute_command(command)

        finally:
            # 清理临时文件
            try:
                os.unlink(temp_file)
                self.execute_command(f"rm -f {remote_temp_file}")
            except:
                pass

    def list_files(self, directory: str = ".") -> List[str]:
        """列出远程目录文件"""
        try:
            command = f"ls -la {directory}"
            output, error, exit_code = self.execute_command(command)
            if exit_code == 0:
                files = [line.split()[-1] for line in output.split('\n') if line and not line.startswith('total')]
                return files
            return []
        except:
            return []

    def check_file_exists(self, file_path: str) -> bool:
        """检查文件是否存在"""
        try:
            self.sftp_client.stat(file_path)
            return True
        except:
            return False

    def get_conda_environments(self) -> List[str]:
        """获取conda环境列表"""
        output, error, exit_code = self.execute_command("conda env list")
        if exit_code == 0:
            envs = []
            for line in output.split('\n'):
                if line and not line.startswith('#') and not line.startswith('Name'):
                    parts = line.split()
                    if parts:
                        envs.append(parts[0])
            return envs
        return []

    def activate_conda_env(self, env_name: str) -> str:
        """生成激活conda环境的命令前缀"""
        return f"source ~/anaconda3/etc/profile.d/conda.sh && conda activate {env_name} && "

def main():
    """主函数 - 提供交互式界面"""
    executor = RemoteServerExecutor()

    if not executor.connect():
        print("❌ 无法连接到服务器")
        return

    try:
        print("\n🚀 远程服务器执行器已就绪")
        print("可用命令:")
        print("  python <代码>     - 运行Python代码")
        print("  r <代码>          - 运行R代码")
        print("  shell <命令>      - 执行Shell命令")
        print("  upload <本地路径> <远程路径> - 上传文件")
        print("  download <远程路径> <本地路径> - 下载文件")
        print("  ls <目录>         - 列出文件")
        print("  conda list        - 列出conda环境")
        print("  quit              - 退出")

        while True:
            try:
                user_input = input("\n➤ ").strip()

                if not user_input:
                    continue

                if user_input.lower() in ['quit', 'exit', 'q']:
                    break

                # 解析命令
                parts = user_input.split(maxsplit=1)
                command = parts[0].lower()

                if command == 'python' and len(parts) > 1:
                    code = parts[1]
                    output, error, exit_code = executor.run_python_code(code)
                    if exit_code != 0:
                        print(f"❌ Python执行失败: {error}")

                elif command == 'r' and len(parts) > 1:
                    code = parts[1]
                    output, error, exit_code = executor.run_r_code(code)
                    if exit_code != 0:
                        print(f"❌ R执行失败: {error}")

                elif command == 'shell' and len(parts) > 1:
                    shell_cmd = parts[1]
                    output, error, exit_code = executor.execute_command(shell_cmd)
                    if exit_code != 0:
                        print(f"❌ 命令执行失败: {error}")

                elif command == 'upload' and len(parts) > 1:
                    upload_parts = parts[1].split(maxsplit=1)
                    if len(upload_parts) == 2:
                        local_path, remote_path = upload_parts
                        executor.upload_file(local_path, remote_path)
                    else:
                        print("❌ 用法: upload <本地路径> <远程路径>")

                elif command == 'download' and len(parts) > 1:
                    download_parts = parts[1].split(maxsplit=1)
                    if len(download_parts) == 2:
                        remote_path, local_path = download_parts
                        executor.download_file(remote_path, local_path)
                    else:
                        print("❌ 用法: download <远程路径> <本地路径>")

                elif command == 'ls':
                    directory = parts[1] if len(parts) > 1 else "."
                    files = executor.list_files(directory)
                    print(f"📁 {directory} 中的文件:")
                    for file in files:
                        print(f"  {file}")

                elif command == 'conda':
                    if len(parts) > 1 and parts[1].lower() == 'list':
                        envs = executor.get_conda_environments()
                        print("🐍 可用的conda环境:")
                        for env in envs:
                            print(f"  {env}")
                    else:
                        print("❌ 用法: conda list")

                else:
                    print(f"❌ 未知命令: {command}")

            except KeyboardInterrupt:
                print("\n👋 再见!")
                break
            except Exception as e:
                print(f"❌ 执行出错: {e}")

    finally:
        executor.disconnect()

if __name__ == "__main__":
    main()