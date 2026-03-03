import os
import pandas as pd
import matplotlib.pyplot as plt

# 文件夹路径和文件名列表
folder_path = r'D:\plan B\dataanl\csv\L&V&other'  # 替换为你的文件夹路径
# file_names = ["md_L2-20-02-cell_402all.csv", 
#               "md_L2-20-05-cell_402all.csv", 
#               "md_L2-20-07-cell_402all.csv", 
#               "md_L2-20-10-cell_402all.csv",
#               "md_L2-20-13-cell_402all.csv", 
#               "md_L1-20-cell_402all.csv",
#               ]  # 替换为你的文件名
file_names = ["md_L2-20-10-cell_402all.csv", 
              "md_L2-40-20-cell_402all.csv", 
              "md_L2-60-30-cell_402all.csv", 
              "md_L2-80-40-cell_402all.csv",
              "md_L2-100-50-cell_402all.csv", 
              ]  # 替换为你的文件名

# 定义要绘制的列对
column_pairs = [
    ('ave1', 'average'),
    ('ave2', 'average'),
    ('average', 'L_x'),
    ('ave1', 'L_x'),
    ('ave2', 'L_x'),
    ('ave1', 'ave2')
]

# 创建6个子图
fig, axes = plt.subplots(2, 3, figsize=(18, 12))
axes = axes.ravel()  # 将2D轴数组展平为1D

# 对每个列对创建一个图形
for idx, (y_col, x_col) in enumerate(column_pairs):
    ax = axes[idx]
    
    for file_name in file_names:
        file_path = os.path.join(folder_path, file_name)
        
        # 检查文件是否存在
        if not os.path.exists(file_path):
            print(f"File not found: {file_name}")
            continue
        
        # 读取csv文件
        try:
            data = pd.read_csv(file_path)
            
            # 检查是否包含所需的列
            if y_col in data.columns and x_col in data.columns:
                x = data[x_col]
                y = data[y_col]
                
                # 提取图例名称
                legend_parts = file_name.split("-")
                if len(legend_parts) > 3 and legend_parts[1].isdigit() and legend_parts[2].isdigit():
                    legend_name = f"{legend_parts[1]}-{legend_parts[2]}"
                else:
                    legend_name = file_name  # 如果格式不符合预期，使用完整文件名
                
                ax.plot(x, y, label=legend_name, linewidth=2.0)
                
            else:
                print(f"File {file_name} does not contain required columns: {y_col} and/or {x_col}")
        except Exception as e:
            print(f"Error reading {file_name}: {e}")
    
    # 添加图例和标签
    ax.set_xlabel(x_col)
    ax.set_ylabel(y_col)
    ax.set_title(f"{y_col} vs {x_col}")
    ax.legend()
    
    # 修改坐标轴刻度线
    ax.yaxis.tick_left()  # y轴刻度在左边
    ax.xaxis.tick_bottom()  # x轴刻度在底边
    ax.tick_params(axis='both', direction='in')  # 将刻度线设置为图内部

plt.tight_layout()
plt.show()