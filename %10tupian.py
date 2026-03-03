import os
import shutil

def extract_every_nth_image(source_dir, target_dir, filename_prefix="filename", start=0, end=430, step=10):
    """
    从源文件夹中每n张提取一张图片到目标文件夹
    
    参数:
        source_dir: 源图片文件夹路径
        target_dir: 目标文件夹路径
        filename_prefix: 文件名前缀 (默认"filename")
        start: 起始序号 (默认0)
        end: 结束序号 (默认430)
        step: 间隔步长 (默认10)
    """
    # 创建目标文件夹
    os.makedirs(target_dir, exist_ok=True)
    
    extracted_count = 0
    
    for i in range(start, end + 1, step):
        # 格式化序号为4位数字 (如 20 -> "0020")
        num_str = f"{i:04d}"
        
        # 查找匹配的文件 (如 "prefix.0020.*")
        pattern = f"{filename_prefix}.{num_str}."
        matching_files = [f for f in os.listdir(source_dir) if f.startswith(pattern)]
        
        # 复制找到的文件
        for file in matching_files:
            src_path = os.path.join(source_dir, file)
            dst_path = os.path.join(target_dir, file)
            shutil.copy2(src_path, dst_path)
            extracted_count += 1
            print(f"已复制: {file}")
    
    print(f"\n完成! 共提取了 {extracted_count} 张图片到 {target_dir}")

if __name__ == "__main__":
    # 配置参数
    SOURCE_DIR = r"D:\11211212\1-20-20"  # 替换为你的源文件夹路径
    TARGET_DIR = r"D:\11211212\1-20-20\1-20-20-%10"  # 替换为目标文件夹路径
    FILENAME_PREFIX = "1-20-20"  # 文件名前缀，根据实际情况修改
    START_NUM = 0      # 起始序号
    END_NUM = 1030      # 结束序号
    STEP = 10         # 间隔步长
    
    extract_every_nth_image(
        source_dir=SOURCE_DIR,
        target_dir=TARGET_DIR,
        filename_prefix=FILENAME_PREFIX,
        start=START_NUM,
        end=END_NUM,
        step=STEP
    )