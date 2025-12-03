#!/usr/bin/env python3
"""
Remote Server Executor 使用示例
"""

from remote_server_executor import RemoteServerExecutor

def example_python_execution():
    """示例: 运行Python代码"""
    executor = RemoteServerExecutor()

    if executor.connect():
        try:
            # 简单的Python代码
            python_code = '''
import sys
print(f"Python版本: {sys.version}")
print("Hello from remote server!")

# 计算斐波那契数列
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

for i in range(10):
    print(f"F({i}) = {fibonacci(i)}")
'''

            print("🐍 执行Python代码:")
            output, error, exit_code = executor.run_python_code(python_code)

            if exit_code == 0:
                print("✅ Python代码执行成功")
            else:
                print(f"❌ 执行失败: {error}")

        finally:
            executor.disconnect()

def example_r_execution():
    """示例: 运行R代码"""
    executor = RemoteServerExecutor()

    if executor.connect():
        try:
            # 简单的R代码
            r_code = '''
# 基本统计计算
x <- c(1, 2, 3, 4, 5, 6, 7, 8, 9, 10)
cat("平均值:", mean(x), "\\n")
cat("标准差:", sd(x), "\\n")
cat("中位数:", median(x), "\\n")

# 创建简单的散点图
png("/tmp/test_plot.png")
plot(x, x^2, main="y = x^2", xlab="x", ylab="y")
dev.off()
cat("图表已保存到 /tmp/test_plot.png\\n")
'''

            print("📊 执行R代码:")
            output, error, exit_code = executor.run_r_code(r_code)

            if exit_code == 0:
                print("✅ R代码执行成功")
            else:
                print(f"❌ 执行失败: {error}")

        finally:
            executor.disconnect()

def example_file_operations():
    """示例: 文件操作"""
    executor = RemoteServerExecutor()

    if executor.connect():
        try:
            # 创建本地测试文件
            local_file = "/tmp/test_upload.txt"
            with open(local_file, 'w') as f:
                f.write("Hello from local machine!\n这是测试文件内容。\n")

            # 上传文件
            remote_file = "/tmp/remote_test.txt"
            if executor.upload_file(local_file, remote_file):
                print("✅ 文件上传成功")

                # 在服务器上查看文件
                output, error, exit_code = executor.execute_command(f"cat {remote_file}")
                if exit_code == 0:
                    print("📄 远程文件内容:")
                    print(output)

                # 下载文件
                download_file = "/tmp/downloaded_test.txt"
                if executor.download_file(remote_file, download_file):
                    print("✅ 文件下载成功")

                # 清理文件
                executor.execute_command(f"rm {remote_file}")
                os.remove(local_file)
                os.remove(download_file)

        finally:
            executor.disconnect()

def example_conda_management():
    """示例: Conda环境管理"""
    executor = RemoteServerExecutor()

    if executor.connect():
        try:
            # 列出conda环境
            envs = executor.get_conda_environments()
            print("🐍 可用conda环境:")
            for env in envs:
                print(f"  - {env}")

            # 在特定环境中运行Python代码
            if 'base' in envs:
                env_prefix = executor.activate_conda_env('base')
                python_code = '''
import sys
print("在base环境中运行Python")
print(f"Python路径: {sys.executable}")
'''

                command = env_prefix + f"python3 -c '{python_code}'"
                output, error, exit_code = executor.execute_command(command)

                if exit_code == 0:
                    print("✅ 在conda环境中执行成功")
                    print(output)

        finally:
            executor.disconnect()

if __name__ == "__main__":
    print("🚀 Remote Server Executor 使用示例\n")

    print("1. Python代码执行示例")
    example_python_execution()

    print("\n" + "="*50 + "\n")

    print("2. R代码执行示例")
    example_r_execution()

    print("\n" + "="*50 + "\n")

    print("3. 文件操作示例")
    example_file_operations()

    print("\n" + "="*50 + "\n")

    print("4. Conda环境管理示例")
    example_conda_management()

    print("\n✅ 所有示例执行完成!")