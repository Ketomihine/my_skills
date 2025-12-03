#!/usr/bin/env python3
"""
SSH执行方式性能对比分析
🏎️ sshpass vs paramiko 谁是真正的速度之王？
"""

import subprocess
import time
import sys
import os

class PerformanceTester:
    """性能测试器"""

    def __init__(self):
        self.server = "10.71.223.11"
        self.port = "2222"
        self.user = "zhy"
        self.password = "55695543zhu"

    def test_sshpass_method(self, test_command: str) -> dict:
        """测试sshpass方法"""
        print(f"🚀 测试sshpass方法: {test_command[:30]}...")

        # 构建sshpass命令
        full_command = f'sshpass -p "{self.password}" ssh -p {self.port} {self.user}@{self.server} "{test_command}"'

        start_time = time.time()
        try:
            result = subprocess.run(full_command, shell=True, capture_output=True, text=True, timeout=30)
            end_time = time.time()

            return {
                "method": "sshpass",
                "success": result.returncode == 0,
                "execution_time": end_time - start_time,
                "output_length": len(result.stdout) if result.stdout else 0,
                "error": result.stderr if result.stderr else None
            }
        except Exception as e:
            return {
                "method": "sshpass",
                "success": False,
                "execution_time": time.time() - start_time,
                "output_length": 0,
                "error": str(e)
            }

    def test_paramiko_method(self, test_command: str) -> dict:
        """测试paramiko方法"""
        print(f"🐍 测试paramiko方法: {test_command[:30]}...")

        try:
            import paramiko

            start_time = time.time()
            ssh = paramiko.SSHClient()
            ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
            ssh.connect(self.server, port=int(self.port), username=self.user, password=self.password)

            stdin, stdout, stderr = ssh.exec_command(test_command)
            output = stdout.read().decode()
            error = stderr.read().decode()

            ssh.close()
            end_time = time.time()

            return {
                "method": "paramiko",
                "success": True,
                "execution_time": end_time - start_time,
                "output_length": len(output),
                "error": error if error else None
            }
        except Exception as e:
            return {
                "method": "paramiko",
                "success": False,
                "execution_time": time.time() - start_time,
                "output_length": 0,
                "error": str(e)
            }

    def run_comparison(self):
        """运行性能对比测试"""
        print("🏁 SSH执行方式性能对比大赛开始！")
        print("=" * 60)

        # 测试命令列表
        test_commands = [
            ("echo 'Hello World!'", "简单命令测试"),
            ("python3 -c 'print(2+2)'", "Python简单计算"),
            ("date", "系统命令测试"),
            ("ls -la /tmp | head -5", "文件列表测试"),
            ("python3 -c 'import numpy as np; print(np.random.rand(5))'", "Python库导入测试"),
            ("df -h", "磁盘信息测试"),
            ("free -h", "内存信息测试")
        ]

        results = []

        for command, description in test_commands:
            print(f"\n📊 测试: {description}")
            print("-" * 40)

            # 测试sshpass
            sshpass_result = self.test_sshpass_method(command)

            # 测试paramiko
            paramiko_result = self.test_paramiko_method(command)

            results.append({
                "description": description,
                "command": command,
                "sshpass": sshpass_result,
                "paramiko": paramiko_result
            })

            # 显示对比结果
            print(f"🏎️ sshpass: {'✅' if sshpass_result['success'] else '❌'} | "
                  f"⏱️ {sshpass_result['execution_time']:.3f}s | "
                  f"📏 {sshpass_result['output_length']} chars")
            print(f"🐍 paramiko: {'✅' if paramiko_result['success'] else '❌'} | "
                  f"⏱️ {paramiko_result['execution_time']:.3f}s | "
                  f"📏 {paramiko_result['output_length']} chars")

            if sshpass_result['success'] and paramiko_result['success']:
                speed_diff = paramiko_result['execution_time'] - sshpass_result['execution_time']
                if abs(speed_diff) > 0.01:
                    winner = "sshpass" if speed_diff > 0 else "paramiko"
                    print(f"🏆 {winner} 更快 {abs(speed_diff):.3f}s")
                else:
                    print("🤝 速度相当")

        return results

    def analyze_results(self, results):
        """分析测试结果"""
        print("\n" + "=" * 60)
        print("📈 性能分析报告")
        print("=" * 60)

        sshpass_times = []
        paramiko_times = []
        sshpass_success = 0
        paramiko_success = 0

        for result in results:
            if result["sshpass"]["success"]:
                sshpass_times.append(result["sshpass"]["execution_time"])
                sshpass_success += 1
            if result["paramiko"]["success"]:
                paramiko_times.append(result["paramiko"]["execution_time"])
                paramiko_success += 1

        # 成功率对比
        print(f"📊 成功率对比:")
        print(f"   sshpass: {sshpass_success}/{len(results)} ({sshpass_success/len(results)*100:.1f}%)")
        print(f"   paramiko: {paramiko_success}/{len(results)} ({paramiko_success/len(results)*100:.1f}%)")

        if sshpass_times and paramiko_times:
            # 平均执行时间对比
            avg_sshpass = sum(sshpass_times) / len(sshpass_times)
            avg_paramiko = sum(paramiko_times) / len(paramiko_times)

            print(f"\n⏱️ 平均执行时间:")
            print(f"   sshpass: {avg_sshpass:.3f}s")
            print(f"   paramiko: {avg_paramiko:.3f}s")

            speed_diff = ((avg_paramiko - avg_sshpass) / avg_sshpass) * 100
            if abs(speed_diff) > 5:
                winner = "sshpass" if speed_diff > 0 else "paramiko"
                print(f"\n🏆 结论: {winner} 平均快 {abs(speed_diff):.1f}%")

        # 优缺点分析
        print(f"\n🔍 优缺点分析:")
        print(f"🚀 sshpass优势:")
        print(f"   ✅ 更快 - 直接系统调用，无Python开销")
        print(f"   ✅ 更轻量 - 无需额外Python库")
        print(f"   ✅ 更简单 - 一行命令搞定")
        print(f"   ✅ 更搞笑 - 配合巫师主题更骚气")

        print(f"\n🐍 paramiko优势:")
        print(f"   ✅ 更安全 - 密码不暴露在shell中")
        print(f"   ✅ 更灵活 - 支持复杂SSH操作")
        print(f"   ✅ 更稳定 - 内置错误处理")
        print(f"   ✅ 更可控 - 精细的连接管理")

def main():
    """主函数"""
    print("🎯 SSH执行方式性能对比工具")

    # 检查sshpass
    try:
        subprocess.run(["which", "sshpass"], check=True, capture_output=True)
        print("✅ sshpass已安装，准备测试")
    except subprocess.CalledProcessError:
        print("❌ sshpass未安装")
        print("📦 安装方法:")
        print("   macOS: brew install hudochenkov/sshpass/sshpass")
        print("   Ubuntu: sudo apt-get install sshpass")
        return

    tester = PerformanceTester()
    results = tester.run_comparison()
    tester.analyze_results(results)

    print(f"\n🎉 性能测试完成！")
    print(f"💡 建议: 日常简单命令用sshpass，复杂操作用paramiko")

if __name__ == "__main__":
    main()