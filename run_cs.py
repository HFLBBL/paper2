import subprocess

def run_analysis(folder_path, base_filename, start, end, offset):
    command = [
        "python",
        "cs.py",  # 确保cs.py在相同目录或系统路径中
        folder_path,
        base_filename,
        str(start),
        str(end),
        str(offset)
    ]
    
    try:
        subprocess.run(command, check=True)
        print(f"分析完成！路径：{folder_path}")
    except subprocess.CalledProcessError as e:
        print(f"执行出错，错误码：{e.returncode}，路径：{folder_path}")

def main():
    # 修改后的配置（键名与函数参数匹配）
    configs = [
        {
            "folder_path": r'D:\plan B\dataanl\csv\L2-60-30-cell',
            "base_filename": 'L2-60-30-cell',
            "start": 0,          # 修改键名
            "end": 230,          # 修改键名
            "offset": 0.2        # 修改键名
        },
        {
            "folder_path": r'D:\plan B\dataanl\csv\L2-80-40-cell',
            "base_filename": 'L2-80-40-cell',
            "start": 0,
            "end": 170,
            "offset": 0.2
        }
        # 可以添加更多配置...
    ]
    
    for config in configs:
        run_analysis(**config)

if __name__ == "__main__":
    main()