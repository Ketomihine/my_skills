#!/usr/bin/env python3
"""
测试R代码执行是否使用正确的R路径
"""

import sys
import os
from remote_server_executor import RemoteServerExecutor

def test_r_execution():
    """测试R代码执行"""
    print("🧪 测试R代码执行路径...")

    executor = RemoteServerExecutor()

    if executor.connect():
        try:
            # 简单的R代码测试
            r_code = '''
# 测试R环境信息
cat("R version info:\n")
print(version$version.string)

# 简单计算
x <- c(1, 2, 3, 4, 5)
cat("Mean of 1:5:", mean(x), "\\n")
cat("Sum of 1:5:", sum(x), "\\n")
'''

            print("📊 执行R代码测试:")
            output, error, exit_code = executor.run_r_code(r_code)

            if exit_code == 0:
                print("✅ R代码执行成功！")
                print("📋 输出结果:")
                print(output)
            else:
                print(f"❌ R代码执行失败: {error}")

            # 测试R路径
            print("\n🔍 检查R路径:")
            path_output, path_error, path_exit = executor.execute_command("which R && /usr/bin/R --version | head -1")
            if path_exit == 0:
                print("✅ R路径检查成功:")
                print(path_output)
            else:
                print(f"❌ R路径检查失败: {path_error}")

        finally:
            executor.disconnect()

if __name__ == "__main__":
    test_r_execution()