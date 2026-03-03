import os
import re
import pandas as pd

# 定义文件夹路径
folder_path = r'D:\plan B\dataanl\csv\LS'  # 替换为你的文件夹路径
somename = 'L2-11-01-20-cel'  # 替换为你的文件名前缀（注意这里仍然是cel，因为我们要在代码中替换它）
new_somename = 'L2-11-01-20-cell'  # 新的文件名前缀

# 遍历文件夹中的所有文件
for filename in os.listdir(folder_path):
    # 匹配文件名模式
    match = re.match(r'^{}_(\d+)\.csv$'.format(re.escape(somename)), filename)
    if match:
        # 获取原始的文件编号
        original_number = int(match.group(1))
        # 计算新的文件编号
        new_number = original_number + 62
        # 生成新的文件名（注意使用new_somename和新的编号）
        new_filename = '{}_{}.csv'.format(new_somename, new_number)
        # 获取文件的完整路径
        file_path = os.path.join(folder_path, filename)
        new_file_path = os.path.join(folder_path, new_filename)

        print(f"文件 {file_path} 处理中...")
        
        # 读取CSV文件
        df = pd.read_csv(file_path)
        
        # 检查是否存在列T
        if 'Time' in df.columns:
            # 将列T的数据加上差值
            df['Time'] += 22.6172
            
            # 将修改后的数据写入新的CSV文件
            df.to_csv(new_file_path, index=False)

            print(f"文件 {file_path} 已重命名为 {new_file_path} 并处理成功")
        else:
            print(f"列Time不存在于文件 {file_path}")

print("处理完成。")