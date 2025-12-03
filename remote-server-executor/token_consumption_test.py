#!/usr/bin/env python3
"""
Token消耗对比测试 - 真实服务器任务
比较不同方法的token使用效率
"""

import paramiko
import subprocess
import time
import json
from datetime import datetime

class TokenConsumptionTester:
    """Token消耗测试器"""

    def __init__(self):
        self.server = "10.71.223.11"
        self.port = "2222"
        self.user = "zhy"
        self.password = "55695543zhu"

    def test_with_paramiko(self, task_description: str, commands: list) -> dict:
        """使用paramiko执行任务"""
        print(f"🐍 Paramiko方法执行: {task_description}")

        start_time = time.time()
        tokens_used = 0

        try:
            ssh = paramiko.SSHClient()
            ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
            ssh.connect(self.server, port=int(self.port), username=self.user, password=self.password)

            results = []
            for cmd in commands:
                stdin, stdout, stderr = ssh.exec_command(cmd)
                output = stdout.read().decode()
                error = stderr.read().decode()

                # 估算token消耗 (简化估算)
                tokens_used += len(cmd.split()) + len(output.split()) + 50  # 命令+输出+开销

                results.append({
                    "command": cmd,
                    "output_length": len(output),
                    "success": len(error) == 0
                })

            ssh.close()
            execution_time = time.time() - start_time

            return {
                "method": "paramiko",
                "execution_time": execution_time,
                "tokens_used": tokens_used,
                "commands_count": len(commands),
                "results": results,
                "success": True
            }

        except Exception as e:
            return {
                "method": "paramiko",
                "execution_time": time.time() - start_time,
                "tokens_used": tokens_used,
                "commands_count": len(commands),
                "error": str(e),
                "success": False
            }

    def test_with_sshpass(self, task_description: str, commands: list) -> dict:
        """使用sshpass执行任务"""
        print(f"🚀 SSHpass方法执行: {task_description}")

        start_time = time.time()
        tokens_used = 0
        results = []

        for cmd in commands:
            full_command = f'sshpass -p "{self.password}" ssh -p {self.port} {self.user}@{self.server} "{cmd}"'

            try:
                result = subprocess.run(full_command, shell=True, capture_output=True, text=True, timeout=30)

                # 估算token消耗
                tokens_used += len(full_command.split()) + len(result.stdout.split()) + 100  # 更高的开销估算

                results.append({
                    "command": cmd,
                    "output_length": len(result.stdout),
                    "success": result.returncode == 0
                })

            except Exception as e:
                results.append({
                    "command": cmd,
                    "output_length": 0,
                    "success": False,
                    "error": str(e)
                })

        execution_time = time.time() - start_time

        return {
            "method": "sshpass",
            "execution_time": execution_time,
            "tokens_used": tokens_used,
            "commands_count": len(commands),
            "results": results,
            "success": True
        }

    def run_real_task_test(self):
        """运行真实任务测试"""
        print("🎯 真实服务器任务Token消耗对比测试")
        print("=" * 60)

        # 真实任务：检查ncr文件夹并分析数据
        real_task = "检查ncr文件夹并分析DCM数据集"

        commands = [
            "echo '开始分析ncr文件夹...'",
            "ls -la /media/zhy/zhydata/ncr",
            "du -sh /media/zhy/zhydata/ncr/*",
            "find /media/zhy/zhydata/ncr -name '*.Robj' | wc -l",
            "find /media/zhy/zhydata/ncr -name '*.csv' | wc -l",
            "ls -lh /media/zhy/zhydata/ncr/GSE183852_*.Robj",
            "head -3 /media/zhy/zhydata/ncr/metadata_analysis/*.R | head -10",
            "python3 --version",
            "R --version | head -1",
            "conda env list | head -5"
        ]

        print(f"📋 任务描述: {real_task}")
        print(f"🔢 命令数量: {len(commands)}")
        print("-" * 60)

        # 测试paramiko方法
        paramiko_result = self.test_with_paramiko(real_task, commands)

        # 测试sshpass方法
        sshpass_result = self.test_with_sshpass(real_task, commands)

        return paramiko_result, sshpass_result

    def analyze_token_efficiency(self, paramiko_result, sshpass_result):
        """分析token效率"""
        print("\n" + "=" * 60)
        print("📊 Token消耗分析报告")
        print("=" * 60)

        # 基本对比
        print(f"🐍 Paramiko方法:")
        print(f"   ⏱️  执行时间: {paramiko_result['execution_time']:.2f}s")
        print(f"   🪙 Token消耗: {paramiko_result['tokens_used']}")
        print(f"   📝 命令数量: {paramiko_result['commands_count']}")
        print(f"   ✅ 成功率: {sum(1 for r in paramiko_result['results'] if r['success'])}/{len(paramiko_result['results'])}")

        print(f"\n🚀 SSHpass方法:")
        print(f"   ⏱️  执行时间: {sshpass_result['execution_time']:.2f}s")
        print(f"   🪙 Token消耗: {sshpass_result['tokens_used']}")
        print(f"   📝 命令数量: {sshpass_result['commands_count']}")
        print(f"   ✅ 成功率: {sum(1 for r in sshpass_result['results'] if r['success'])}/{len(sshpass_result['results'])}")

        # Token效率对比
        if paramiko_result['tokens_used'] > 0 and sshpass_result['tokens_used'] > 0:
            token_diff = sshpass_result['tokens_used'] - paramiko_result['tokens_used']
            token_efficiency = (token_diff / paramiko_result['tokens_used']) * 100

            print(f"\n🏆 Token效率对比:")
            print(f"   Paramiko更节省: {abs(token_diff)} tokens ({abs(token_efficiency):.1f}%)")

            if token_efficiency > 0:
                print(f"   🥇 Paramiko在token效率上获胜！")
            else:
                print(f"   🥇 SSHpass在token效率上获胜！")

        # 时间效率对比
        time_diff = sshpass_result['execution_time'] - paramiko_result['execution_time']
        if abs(time_diff) > 0.1:
            faster = "Paramiko" if time_diff > 0 else "SSHpass"
            print(f"   ⚡ {faster}在执行速度上更快 {abs(time_diff):.2f}s")

        # 综合评分
        paramiko_score = self.calculate_efficiency_score(paramiko_result)
        sshpass_score = self.calculate_efficiency_score(sshpass_result)

        print(f"\n🎯 综合效率评分:")
        print(f"   Paramiko: {paramiko_score:.1f}/100")
        print(f"   SSHpass: {sshpass_score:.1f}/100")

        winner = "Paramiko" if paramiko_score > sshpass_score else "SSHpass"
        print(f"   🏆 总体胜出者: {winner}")

    def calculate_efficiency_score(self, result):
        """计算效率评分"""
        if not result['success']:
            return 0

        # 基础分数
        score = 50

        # 成功率加分
        success_rate = sum(1 for r in result['results'] if r['success']) / len(result['results'])
        score += success_rate * 20

        # Token效率 (token越少越好)
        if result['tokens_used'] > 0:
            token_efficiency = max(0, 20 - (result['tokens_used'] / 100))
            score += token_efficiency

        # 时间效率 (时间越短越好)
        time_efficiency = max(0, 10 - result['execution_time'])
        score += time_efficiency

        return min(100, score)

def main():
    """主函数"""
    print("🔬 Token消耗对比测试器")

    tester = TokenConsumptionTester()
    paramiko_result, sshpass_result = tester.run_real_task_test()
    tester.analyze_token_efficiency(paramiko_result, sshpass_result)

    print(f"\n💡 结论建议:")
    print(f"   - Token敏感场景: 选择更节省token的方法")
    print(f"   - 速度敏感场景: 选择执行更快的方法")
    print(f"   - 稳定性要求: 选择成功率更高的方法")

    print(f"\n🎉 测试完成！")

if __name__ == "__main__":
    main()