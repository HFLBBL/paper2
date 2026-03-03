import os
import pandas as pd
import numpy as np
from scipy.interpolate import griddata
import sys

def main(folder_path, base_filename, start_num, end_num, offset_value):
    # 定义输出文件的放置位置（与输入文件夹同级的L&V&other目录）
    output_directory = os.path.join(os.path.dirname(folder_path), 'L&V&other')
    os.makedirs(output_directory, exist_ok=True)

    # 用于存储输出行的列表
    output_rows = []

    # 遍历文件夹中的所有文件
    for filename in sorted(os.listdir(folder_path)):
        # 检查文件名是否以指定的基本文件名前缀开头，并以 .csv 结尾
        if filename.startswith(base_filename + '_') and filename.endswith('.csv'):
            # 从文件名中提取编号
            file_number = int(filename.split('_')[1].split('.')[0])

            # 判断文件编号是否在指定范围内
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

                # 计算eta >= 0.5的值的数量, 除以201作为average
                E = np.sum(grid_eta >= 0.5)
                average = (E / 1001.0 - 1.0)/5.0

                # 计算 eta >= 0.5 且 y > 100 的值的数量
                mask_ave1 = (grid_eta >= 0.5) & (grid_y > 100)
                E_ave1 = np.sum(mask_ave1)
                ave1 = (E_ave1 / 500.0 - 1.0)/5.0
 
                # 计算 eta >= 0.5 且 y < 100 的值的数量
                mask_ave2 = (grid_eta >= 0.5) & (grid_y < 100)
                E_ave2 = np.sum(mask_ave2)
                ave2 = (E_ave2 / 500.0 - 1.0)/5.0

                # 提取T列的值
                T = df['Time'].iloc[0]

                # 准备输出行
                output_row = [file_number, T, max_x, max_y, min_x, min_y, average, ave1, ave2]
                output_rows.append(output_row)

                # 展示进度
                print(f"处理文件编号：{file_number}")

    # 准备输出文件的列名
    output_columns = ['step', 'T', 'L_x', 'L_y', 'V_x', 'V_y', 'average', 'ave1', 'ave2']

    # 对输出行按step升序排序
    output_rows.sort(key=lambda x: x[0])

    # 准备输出文件的完整路径
    output_filename = f"md_{base_filename}_402all.csv"
    output_file_path = os.path.join(output_directory, output_filename)

    # 将输出行写入CSV文件
    with open(output_file_path, 'w', newline='') as csvfile:
        csvfile.write(','.join(output_columns) + '\n')
        for row in output_rows:
            csvfile.write(','.join(map(str, row)) + '\n')

    print(f"结果已保存到 {output_file_path}")

if __name__ == "__main__":
    if len(sys.argv) != 6:
        print("用法: python cs.py <folder_path> <base_filename> <start_num> <end_num> <offset_value>")
        sys.exit(1)
    
    folder_path = sys.argv[1]
    base_filename = sys.argv[2]
    start_num = int(sys.argv[3])
    end_num = int(sys.argv[4])
    offset_value = float(sys.argv[5])
    
    main(folder_path, base_filename, start_num, end_num, offset_value)