#!/usr/bin/env python3
"""
安装Seurat包到conda环境
"""

import paramiko

def install_seurat():
    """安装Seurat包"""
    print("🔍 安装Seurat包到conda环境...")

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

        # 安装Seurat到base环境
        print(f"\n🚀 安装Seurat到base环境...")
        install_cmd = '''
conda install -c conda-forge -y seurat seuratobject r-rcpp
'''

        stdin, stdout, stderr = ssh.exec_command(install_cmd, timeout=300)

        print("📋 安装输出:")
        print(stdout.read().decode())

        if stderr.read().decode():
            print("⚠️ 警告信息:")
            print(stderr.read().decode())

        # 验证安装
        print(f"\n🔍 验证Seurat安装...")
        verify_cmd = '''
conda activate base && /home/zhy/anaconda3/envs/base/bin/R --vanilla -e "if(requireNamespace('Seurat', quietly=TRUE)) cat('✅ Seurat安装成功!') else cat('❌ Seurat安装失败!')"
'''

        stdin, stdout, stderr = ssh.exec_command(verify_cmd, timeout=180)
        result = stdout.read().decode()
        print(result)

        ssh.close()

    except Exception as e:
        print(f"❌ 安装失败: {e}")

if __name__ == "__main__":
    install_seurat()