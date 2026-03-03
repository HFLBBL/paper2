import os
import pandas as pd

# 定义文件夹路径和基本文件名前缀
folder_path = r'D:\plan B\dataanl\csv\L2-11-05z-20-cell'  # 替换为你的文件夹路径
base_filename = 'L2-11-05z-20-cell'  # 你可以更改这个前缀

# 定义输出文件的放置位置
output_directory = r'D:\plan B\dataanl\csv\L&V&other'  # 替换为你想要放置输出文件的路径

# 用于存储输出行的列表
output_rows = []

# 输入编号范围
start_num = int(input("请输入开始编号："))
end_num = int(input("请输入结束编号："))

# 遍历文件夹中的所有文件
for filename in sorted(os.listdir(folder_path)):
    # 检查文件名是否符合条件：以基本文件名开头，并且是.csv文件
    if filename.startswith(base_filename + '_') and filename.endswith('.csv'):
        # 从文件名中提取编号（假设编号位于基本文件名和 .csv 之间）
        file_number = int(filename.split('_')[1].split('.')[0])

        # 判断文件编号是否在用户指定的范围内
        if start_num <= file_number <= end_num:
            # 读取CSV文件
            file_path = os.path.join(folder_path, filename)
            df = pd.read_csv(file_path)

            # 提取T列的值（假设所有T值相同，取第一个即可）
            T = df['Time'].iloc[0]

            # 找出eta >= 0.5对应的x中的最大值
            L = df[df['eta'] >= 0.5]['mesh_model_coordinates:0'].max()

            # 找出y > 100范围内eta <= 0.5对应的x中的最小值
            filtered_df = df[(df['eta'] <= 0.5) & (df['mesh_model_coordinates:1'] > 100)]
            V1 = filtered_df['mesh_model_coordinates:0'].min() - 1 if not filtered_df.empty else float('nan')

            # 准备输出行（包含文件编号、T、L和V1）
            output_row = [file_number, T, L, V1]

            # 将输出行添加到列表中
            output_rows.append(output_row)

            # 展示进度
            print(f"处理文件编号：{file_number}")

# 准备输出文件的列名
output_columns = ['step', 'T', 'L', 'V1']

# 对输出行按step升序排序
output_rows.sort(key=lambda x: x[0])

# 准备输出文件的完整路径
output_file_path = os.path.join(output_directory, f"{base_filename}_L.csv")

# 将输出行写入CSV文件
with open(output_file_path, 'w', newline='') as csvfile:
    # 写入列名作为标题行
    csvfile.write(','.join(output_columns) + '\n')
    # 写入每一行输出数据
    for row in output_rows:
        csvfile.write(','.join(map(str, row)) + '\n')

print(f"结果已保存到 {output_file_path}，并按step升序排序。")
