#!/usr/bin/env python3
"""
直接分析Robj文件 - 最简单的方法
"""

import paramiko

def direct_robj_analysis():
    """直接分析Robj文件"""
    print("🔍 直接分析GSE183852_DCM_Integrated.Robj...")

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

        # 直接执行R命令
        print(f"\n🚀 直接执行R命令 (5分钟超时)...")

        r_command = '''
cd /media/zhy/zhydata/ncr && /usr/bin/R --vanilla << 'EOF'
# 简单分析12GB的Robj文件
cat("🔍 开始分析GSE183852_DCM_Integrated.Robj\\n")

# 只加载对象名，不加载完整内容
cat("🔄 正在获取对象信息...\\n")
tryCatch({
    load("GSE183852_DCM_Integrated.Robj")
    cat("✅ 文件加载成功!\\n")

    # 快速显示对象信息
    objects <- ls()
    cat("📋 发现", length(objects), "个对象:\\n")

    for(i in 1:length(objects)) {
        obj_name <- objects[i]
        cat(sprintf("\\n🔍 对象 %d: %s\\n", i, obj_name))

        obj <- get(obj_name)
        cat("📊 类型:", paste(class(obj), collapse=", "), "\\n")

        if(any(c("Seurat", "SeuratObject") %in% class(obj))) {
            cat("🎯 Seurat对象!\\n")
            if("RNA" %in% names(obj@assays)) {
                cat("📊 细胞数:", ncol(obj), "\\n")
                cat("🧬 基因数:", nrow(obj@assays$RNA@counts), "\\n")
            }
            if("meta.data" %in% slotNames(obj)) {
                meta_cols <- colnames(obj@meta.data)
                cat("📋 Metadata列数:", length(meta_cols), "\\n")
                cat("📝 前10列名:\\n")
                for(j in 1:min(length(meta_cols), 10)) {
                    cat(sprintf("   %2d. %s\\n", j, meta_cols[j]))
                }
            }
        }
    }

    cat("\\n✅ 分析完成!\\n")

}, error = function(e) {
    cat("❌ 加载失败:", e$message, "\\n")
    cat("💡 文件可能太大或内存不足\\n")
})
EOF
'''

        # 执行R命令
        stdin, stdout, stderr = ssh.exec_command(r_command, timeout=300)

        output = stdout.read().decode()
        error = stderr.read().decode()

        if output:
            print("📊 分析结果:")
            print(output)
        if error:
            print(f"⚠️  错误信息:")
            print(error)

        ssh.close()

    except Exception as e:
        print(f"❌ 分析失败: {e}")

if __name__ == "__main__":
    direct_robj_analysis()