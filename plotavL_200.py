import os
import pandas as pd
import matplotlib.pyplot as plt

# 文件夹路径和文件名列表
folder_path = r'D:\plan B\dataanl\csv\L&V&other'  # 替换为你的文件夹路径
file_names = ["mdL2-20-02-cell_327all.csv", 
              "mdL2-20-05-cell_327all.csv", 
              "mdL2-20-07-cell_327all.csv", 
              "mdL2-20-10-cell_327all.csv",
              "mdL2-20-13-cell_327all.csv", 
              "mdL1-20-20-cell_327all.csv",
              ]  # 替换为你的文件名

# 图形绘制
plt.figure(figsize=(10, 6))

for file_name in file_names:
    file_path = os.path.join(folder_path, file_name)
    
    # 检查文件是否存在
    if not os.path.exists(file_path):
        print(f"File not found: {file_name}")
        continue
    
    # 读取csv文件
    try:
        data = pd.read_csv(file_path)
        
        # 检查是否包含某些列
        if 'L_x' in data.columns and 'average' in data.columns:
            x = data['L_x']
            y = data['average'] / 200
            
            # 提取图例名称
            legend_parts = file_name.split("-")
            if len(legend_parts) > 3 and legend_parts[1].isdigit() and legend_parts[2].isdigit():
                legend_name = f"{legend_parts[1]}-{legend_parts[2]}"
            else:
                legend_name = "Invalid Format"
                print(f"File name format issue: {file_name}")
            
            plt.plot(x, y, label=legend_name, linewidth=3.0)  # 使用折线图
            # plt.plot(x, y, label=legend_name, marker='o')  # 使用散点图
        else:
            print(f"File {file_name} does not contain required columns.")
    except Exception as e:
        print(f"Error reading {file_name}: {e}")

# 添加图例和标签
plt.xlabel("L")
plt.ylabel("average/L")  # 更新ylabel以反映y的实际含义
plt.title("Charging percentage")
plt.legend()

# 修改坐标轴刻度线
plt.gca().yaxis.tick_left()  # y轴刻度在左边
plt.gca().xaxis.tick_bottom()  # x轴刻度在底边
plt.tick_params(axis='both', direction='in')  # 将刻度线设置为图内部

# 不显示网格（如果需要显示网格，可以移除或注释掉这一行）
# plt.grid(False)
plt.tight_layout()

# 显示图形
plt.show()