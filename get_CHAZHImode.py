import os
import pandas as pd
import numpy as np
from scipy.interpolate import griddata
import matplotlib.pyplot as plt

# 定义文件夹路径和基本文件名前缀
folder_path = r'D:\plan B\dataanl\csv\L2-100-50-cell'  # 替换为你的文件夹路径
base_filename = 'L2-100-50-cell'  # 你可以更改这个前缀

# 定义输出文件的放置位置
output_directory = r'D:\plan B\dataanl\csv\L&V&other'  # 替换为你想要放置输出文件的路径

# 用于存储输出行的列表
output_rows = []

# 输入编号范围
start_num = int(input("请输入开始编号："))
end_num = int(input("请输入结束编号："))

# 引入可修改的值
offset_value = float(input("请输入最小间隔："))  # 用户输入偏移值

# 遍历文件夹中的所有文件
for filename in sorted(os.listdir(folder_path)):
    # 检查文件名是否以指定的基本文件名前缀开头，并以 .csv 结尾
    if filename.startswith(base_filename + '_') and filename.endswith('.csv'):
        # 从文件名中提取编号（假设编号位于基本文件名和 .csv 之间）
        file_number = int(filename.split('_')[1].split('.')[0])

        # 判断文件编号是否在用户指定的范围内
        if start_num <= file_number <= end_num:

            # 读取CSV文件
            file_path = os.path.join(folder_path, filename)
            df = pd.read_csv(file_path)

            # 提取x, y, eta列
            x = df['mesh_model_coordinates:0']
            y = df['mesh_model_coordinates:1']
            eta = df['eta']

            # 创建插值网格
            grid_x, grid_y = np.linspace(x.min(), x.max(), 1001), np.linspace(y.min(), y.max(), 1001)
            grid_x, grid_y = np.meshgrid(grid_x, grid_y)

            # 使用scipy的griddata进行插值
            grid_eta = griddata((x, y), eta, (grid_x, grid_y), method='cubic')

            # 1. 找出满足条件的点
            mask = grid_eta >= 0.5
            if np.any(mask):
                # 获取所有满足条件的点
                valid_points = np.column_stack((grid_x[mask].ravel(), grid_y[mask].ravel()))
                
                # --- 原有逻辑：寻找最大x对应的点 ---
                max_x_value = np.max(valid_points[:, 0])
                candidates = valid_points[valid_points[:, 0] == max_x_value]
                closest_y_index = np.argmin(np.abs(candidates[:, 1] - 100))
                target_point = candidates[closest_y_index]
                max_x = target_point[0]
                max_y = target_point[1]    
            else:
                max_x, max_y = np.nan, np.nan
            
            # 2. 重新定义最小x的点：grid_eta<0.5的点中x最小且尽量接近grid_y=100的点
            mask_min = grid_eta < 0.5
            if np.any(mask_min):
                # 获取所有满足条件的点
                min_points = np.column_stack((grid_x[mask_min].ravel(), grid_y[mask_min].ravel()))
                
                # 找到x最小的点
                min_x_value = np.min(min_points[:, 0])
                min_x_candidates = min_points[min_points[:, 0] == min_x_value]
                
                # 在这些x最小的点中，找到y最接近100的点
                closest_y_index_min = np.argmin(np.abs(min_x_candidates[:, 1] - 100))
                min_point = min_x_candidates[closest_y_index_min]
                
                # 计算min_x和min_y
                min_x = min_point[0] - offset_value  # x坐标减去偏移值
                min_y = min_point[1]                 # y坐标保持不变
            else:
                min_x, min_y = np.nan, np.nan

            # # 2. 找出y > 100且eta < 0.5对应的x中的最小值，减去offset_value
            # mask_v1 = (grid_y > 100) & (grid_eta < 0.5)
            # if np.any(mask_v1):
            #     min_x_v1 = grid_x[mask_v1].min() - offset_value
            # else:
            #     min_x_v1 = np.nan

            # # 3. y>160且eta>0.5的最大x，记为L_up
            # mask_L_up = (grid_y > 160) & (grid_eta > 0.5)
            # if np.any(mask_L_up):
            #     L_up = grid_x[mask_L_up].max()
            # else:
            #     L_up = np.nan

            # # 4. y>160且eta<0.5的最小x，减去offset_value记为V_top
            # mask_V_top = (grid_y > 160) & (grid_eta < 0.5)
            # if np.any(mask_V_top):
            #     V_top = grid_x[mask_V_top].min() - offset_value
            # else:
            #     V_top = np.nan

            # # 5. y<40且eta>0.5的最大x，记为L_bottom
            # mask_L_bottom = (grid_y < 40) & (grid_eta > 0.5)
            # if np.any(mask_L_bottom):
            #     L_bottom = grid_x[mask_L_bottom].max()
            # else:
            #     L_bottom = np.nan

            # # 6. y>40且eta<0.5的最小x，减去offset_value记为V_bottom
            # mask_V_bottom = (grid_y < 40) & (grid_eta < 0.5)
            # if np.any(mask_V_bottom):
            #     V_bottom = grid_x[mask_V_bottom].min() - offset_value
            # else:
            #     V_bottom = np.nan

            # 7. eta<0.5的最小x，减去offset_value记为V(错误代码)
            # mask_V = grid_eta < 0.5
            # if np.any(mask_V):
            #     V_x = grid_x[mask_V].min() - offset_value
            #     V_y = grid_y[mask_V].min() - offset_value
            # else:
            #     V_x = np.nan
            #     V_y = np.nan

            #8 计算eta >= 0.5的值的数量, 除以201作为average
            E = np.sum(grid_eta >= 0.5)
            average = (E / 1001.0 - 1.0)/5.0 # 注意：这里使用了浮点数除法

            #9 计算 eta >= 0.5 且 y > 100 的值的数量
            mask_ave1 = (grid_eta >= 0.5) & (grid_y > 100)
            E_ave1 = np.sum(mask_ave1)
            ave1 = (E_ave1 / 500.0 - 1.0)/5.0  # 除以100再减去1
 
            #10 计算 eta >= 0.5 且 y < 100 的值的数量
            mask_ave2 = (grid_eta >= 0.5) & (grid_y < 100)
            E_ave2 = np.sum(mask_ave2)
            ave2 = (E_ave2 / 500.0 - 1.0)/5.0  # 除以100再减去1

            # 提取T列的值（假设每个文件的T值都相同，直接取第一个）
            T = df['Time'].iloc[0]

            # 准备输出行
            # output_row = [file_number, T, max_x, max_y, min_x_v1, L_up, V_top, L_bottom, V_bottom, V_x, V_y, average]
            output_row = [file_number, T, max_x, max_y, min_x, min_y, average, ave1, ave2]
            output_rows.append(output_row)

            # 展示进度
            print(f"处理文件编号：{file_number}")

# 准备输出文件的列名
output_columns = ['step', 'T', 'L_x', 'L_y' , 'V_x', 'V_y', 'average', 'ave1', 'ave2']

# 对输出行按step升序排序
output_rows.sort(key=lambda x: x[0])

# 准备输出文件的完整路径
output_file_path = os.path.join(output_directory, 'md' + f"{base_filename}_402all.csv")

# 将输出行写入CSV文件
with open(output_file_path, 'w', newline='') as csvfile:
    csvfile.write(','.join(output_columns) + '\n')
    for row in output_rows:
        csvfile.write(','.join(map(str, row)) + '\n')

print(f"结果已保存到 {output_file_path}")