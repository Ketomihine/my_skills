#!/usr/bin/env python3
"""
简单测试R执行功能
"""

import paramiko

def test_r_execution():
    """直接测试R执行"""
    print("🧪 测试R代码执行...")

    config = {
        'hostname': '10.71.223.11',
        'port': 2222,
        'username': 'zhy',
        'password': '55695543zhu'
    }

    try:
        ssh = paramiko.SSHClient()
        ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
        ssh.connect(**config)
        print("✅ 连接成功!")

        # 测试R路径
        print("\n🔍 检查R路径:")
        stdin, stdout, stderr = ssh.exec_command("which R && ls -la /usr/bin/R")
        output = stdout.read().decode()
        error = stderr.read().decode()
        if output:
            print(output)
        if error:
            print(f"错误: {error}")

        # 测试R执行
        print("\n📊 测试R代码执行:")
        r_code = '''
cat("Testing R execution\\n")
x <- c(1, 2, 3, 4, 5)
cat("Mean:", mean(x), "\\n")
'''

        # 创建临时R文件
        remote_temp = "/tmp/test_r_script.R"
        sftp = ssh.open_sftp()
        with sftp.file(remote_temp, 'w') as f:
            f.write(r_code)

        # 使用/usr/bin/R执行
        command = f"/usr/bin/R --vanilla {remote_temp}"
        print(f"执行命令: {command}")

        stdin, stdout, stderr = ssh.exec_command(command)
        output = stdout.read().decode()
        error = stderr.read().decode()

        if output:
            print("✅ R执行成功:")
            print(output)
        if error:
            print(f"❌ R执行错误:")
            print(error)

        # 清理
        ssh.exec_command(f"rm -f {remote_temp}")
        sftp.close()
        ssh.close()

        print("\n🎉 R测试完成!")

    except Exception as e:
        print(f"❌ 测试失败: {e}")

if __name__ == "__main__":
    test_r_execution()